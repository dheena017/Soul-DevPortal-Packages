"""Core SQLite WAL credit ledger, reservations, quotas, and cost estimators for ai-credits."""

import math
import os
import sqlite3
import tempfile
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .models import (
    AccountQuota,
    CaptureReservationRequest,
    CostEstimateRequest,
    CostEstimateResult,
    CreditBalance,
    CreditsHealthStatus,
    GpuEstimateRequest,
    GpuEstimateResult,
    LedgerTransactionRequest,
    ModelPricing,
    ModelUsageBreakdown,
    QuotaUpdateRequest,
    ReleaseReservationRequest,
    ReservationRecord,
    ReservationRequest,
    TransferRequest,
    TransferResult,
    UsageEvent,
    UsageSummaryResponse,
)

# (input_per_1k_usd, output_per_1k_usd)
_MODEL_PRICING_USD: Dict[str, Tuple[float, float]] = {
    "gemini-2.5-flash": (0.00015, 0.0006),
    "gemini-2.5-flash-lite": (0.000075, 0.0003),
    "gemini-2.5-pro": (0.00125, 0.005),
    "gpt-4o": (0.0025, 0.01),
    "gpt-4o-mini": (0.00015, 0.0006),
    "claude-3-5-sonnet": (0.003, 0.015),
    "default": (0.001, 0.002),
}

# USD per GPU/compute second
_GPU_PRICING_USD: Dict[str, float] = {
    "cpu": 0.00002,
    "t4": 0.00015,
    "l4": 0.00025,
    "a100": 0.00095,
    "h100": 0.0018,
    "default": 0.00025,
}

_CREDITS_PER_USD = 1000


class InsufficientCreditsError(ValueError):
    """Raised when an account lacks available credits for a debit or reservation."""


class QuotaExceededError(ValueError):
    """Raised when a debit or reservation would exceed an account's daily or monthly quota."""


def list_model_pricing() -> List[ModelPricing]:
    """Return all configured token and GPU pricing entries."""
    items = [
        ModelPricing(
            model_id=model_id,
            input_per_1k_usd=rates[0],
            output_per_1k_usd=rates[1],
            kind="token",
        )
        for model_id, rates in sorted(_MODEL_PRICING_USD.items())
    ]
    items.extend(
        ModelPricing(
            model_id=tier,
            gpu_per_second_usd=rate,
            kind="gpu",
        )
        for tier, rate in sorted(_GPU_PRICING_USD.items())
    )
    return items


def register_model_pricing(pricing: ModelPricing) -> ModelPricing:
    """Register or update token or GPU pricing at runtime."""
    if pricing.kind == "gpu":
        if pricing.gpu_per_second_usd < 0:
            raise ValueError("gpu_per_second_usd cannot be negative")
        _GPU_PRICING_USD[pricing.model_id] = pricing.gpu_per_second_usd
    else:
        if pricing.input_per_1k_usd < 0 or pricing.output_per_1k_usd < 0:
            raise ValueError("Token pricing rates cannot be negative")
        _MODEL_PRICING_USD[pricing.model_id] = (
            pricing.input_per_1k_usd,
            pricing.output_per_1k_usd,
        )
    return pricing


def estimate_cost(req: CostEstimateRequest) -> CostEstimateResult:
    """Estimate USD and integer credit cost for a token model invocation."""
    if req.input_tokens < 0 or req.output_tokens < 0:
        raise ValueError("Token counts cannot be negative")
    in_rate, out_rate = _MODEL_PRICING_USD.get(req.model_id, _MODEL_PRICING_USD["default"])
    usd = (req.input_tokens / 1000.0) * in_rate + (req.output_tokens / 1000.0) * out_rate
    credits = max(1, math.ceil(usd * _CREDITS_PER_USD)) if (req.input_tokens + req.output_tokens) > 0 else 0
    return CostEstimateResult(
        model_id=req.model_id,
        estimated_usd=round(usd, 6),
        estimated_credits=credits,
    )


def estimate_gpu_cost(req: GpuEstimateRequest) -> GpuEstimateResult:
    """Estimate USD and integer credit cost for GPU/compute-second usage."""
    if req.seconds < 0:
        raise ValueError("GPU seconds cannot be negative")
    rate = _GPU_PRICING_USD.get(req.gpu_tier, _GPU_PRICING_USD["default"])
    usd = req.seconds * rate
    credits = max(1, math.ceil(usd * _CREDITS_PER_USD)) if req.seconds > 0 else 0
    return GpuEstimateResult(
        gpu_tier=req.gpu_tier,
        seconds=req.seconds,
        estimated_usd=round(usd, 6),
        estimated_credits=credits,
    )


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _day_prefix(now_iso: str) -> str:
    return now_iso[:10]


def _month_prefix(now_iso: str) -> str:
    return now_iso[:7]


class CreditLedger:
    """Atomic SQLite WAL ledger managing balances, usage events, reservations, and quotas."""

    def __init__(self, db_path: str | Path | None = None) -> None:
        if db_path is None:
            db_path = Path(tempfile.gettempdir()) / "soul_devportal_ai_credits.db"
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), isolation_level=None, timeout=10.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _ensure_column(self, conn: sqlite3.Connection, table: str, column: str, ddl_type: str) -> None:
        cols = {row["name"] for row in conn.execute(f"PRAGMA table_info({table});").fetchall()}
        if column not in cols:
            conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} {ddl_type};")

    def _init_schema(self) -> None:
        conn = self._connect()
        try:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS credit_balances (
                    account_id TEXT PRIMARY KEY,
                    balance_credits INTEGER NOT NULL CHECK(balance_credits >= 0),
                    reserved_credits INTEGER NOT NULL DEFAULT 0 CHECK(reserved_credits >= 0),
                    updated_at TEXT NOT NULL
                );
                """
            )
            self._ensure_column(
                conn, "credit_balances", "reserved_credits", "INTEGER NOT NULL DEFAULT 0"
            )

            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS usage_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    account_id TEXT NOT NULL,
                    delta_credits INTEGER NOT NULL,
                    balance_after INTEGER NOT NULL,
                    model_id TEXT NOT NULL,
                    description TEXT NOT NULL,
                    event_type TEXT NOT NULL DEFAULT 'ledger',
                    idempotency_key TEXT,
                    created_at TEXT NOT NULL
                );
                """
            )
            self._ensure_column(conn, "usage_events", "event_type", "TEXT NOT NULL DEFAULT 'ledger'")
            self._ensure_column(conn, "usage_events", "idempotency_key", "TEXT")
            conn.execute(
                """
                CREATE UNIQUE INDEX IF NOT EXISTS idx_usage_events_idem
                ON usage_events(account_id, idempotency_key)
                WHERE idempotency_key IS NOT NULL;
                """
            )

            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS credit_reservations (
                    reservation_id TEXT PRIMARY KEY,
                    account_id TEXT NOT NULL,
                    reserved_credits INTEGER NOT NULL CHECK(reserved_credits > 0),
                    captured_credits INTEGER NOT NULL DEFAULT 0,
                    status TEXT NOT NULL,
                    model_id TEXT NOT NULL,
                    description TEXT NOT NULL,
                    idempotency_key TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                """
            )
            conn.execute(
                """
                CREATE UNIQUE INDEX IF NOT EXISTS idx_reservations_idem
                ON credit_reservations(account_id, idempotency_key)
                WHERE idempotency_key IS NOT NULL;
                """
            )

            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS account_quotas (
                    account_id TEXT PRIMARY KEY,
                    daily_limit_credits INTEGER,
                    monthly_limit_credits INTEGER,
                    low_balance_threshold INTEGER NOT NULL DEFAULT 100,
                    updated_at TEXT NOT NULL
                );
                """
            )
        finally:
            conn.close()

    def _row_to_balance(self, row: sqlite3.Row) -> CreditBalance:
        bal = int(row["balance_credits"])
        res = int(row["reserved_credits"])
        return CreditBalance(
            account_id=row["account_id"],
            balance_credits=bal,
            reserved_credits=res,
            available_credits=max(0, bal - res),
            updated_at=row["updated_at"],
        )

    def _row_to_event(self, row: sqlite3.Row) -> UsageEvent:
        return UsageEvent(
            id=int(row["id"]),
            account_id=row["account_id"],
            delta_credits=int(row["delta_credits"]),
            balance_after=int(row["balance_after"]),
            model_id=row["model_id"],
            description=row["description"],
            event_type=row["event_type"],
            idempotency_key=row["idempotency_key"],
            created_at=row["created_at"],
        )

    def _row_to_reservation(self, row: sqlite3.Row) -> ReservationRecord:
        return ReservationRecord(
            reservation_id=row["reservation_id"],
            account_id=row["account_id"],
            reserved_credits=int(row["reserved_credits"]),
            captured_credits=int(row["captured_credits"]),
            status=row["status"],
            model_id=row["model_id"],
            description=row["description"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def _spent_since(self, conn: sqlite3.Connection, account_id: str, prefix: str) -> int:
        row = conn.execute(
            """
            SELECT COALESCE(SUM(-delta_credits), 0) AS spent
            FROM usage_events
            WHERE account_id = ? AND delta_credits < 0 AND created_at LIKE ?
            """,
            (account_id, f"{prefix}%"),
        ).fetchone()
        return int(row["spent"]) if row is not None else 0

    def _check_quota(self, conn: sqlite3.Connection, account_id: str, amount: int, now_iso: str) -> None:
        qrow = conn.execute(
            "SELECT daily_limit_credits, monthly_limit_credits FROM account_quotas WHERE account_id = ?",
            (account_id,),
        ).fetchone()
        if qrow is None:
            return
        daily_limit = qrow["daily_limit_credits"]
        monthly_limit = qrow["monthly_limit_credits"]
        if daily_limit is not None:
            spent_today = self._spent_since(conn, account_id, _day_prefix(now_iso))
            if spent_today + amount > int(daily_limit):
                raise QuotaExceededError(
                    f"Daily quota exceeded for '{account_id}': {spent_today} + {amount} > {daily_limit}"
                )
        if monthly_limit is not None:
            spent_month = self._spent_since(conn, account_id, _month_prefix(now_iso))
            if spent_month + amount > int(monthly_limit):
                raise QuotaExceededError(
                    f"Monthly quota exceeded for '{account_id}': {spent_month} + {amount} > {monthly_limit}"
                )

    def get_balance(self, account_id: str) -> CreditBalance:
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT account_id, balance_credits, reserved_credits, updated_at FROM credit_balances WHERE account_id = ?",
                (account_id,),
            ).fetchone()
            if row is None:
                return CreditBalance(
                    account_id=account_id,
                    balance_credits=0,
                    reserved_credits=0,
                    available_credits=0,
                    updated_at=_utc_now(),
                )
            return self._row_to_balance(row)
        finally:
            conn.close()

    def list_accounts(self, limit: int = 100) -> List[CreditBalance]:
        """List accounts ordered by most recently updated."""
        conn = self._connect()
        try:
            rows = conn.execute(
                """
                SELECT account_id, balance_credits, reserved_credits, updated_at
                FROM credit_balances
                ORDER BY updated_at DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
            return [self._row_to_balance(r) for r in rows]
        finally:
            conn.close()

    def top_up(self, req: LedgerTransactionRequest) -> UsageEvent:
        if req.amount_credits <= 0:
            raise ValueError("top_up amount_credits must be positive")
        return self._apply_delta(
            req.account_id,
            req.amount_credits,
            req.model_id,
            req.description or "top-up",
            event_type="top_up",
            idempotency_key=req.idempotency_key,
        )

    def debit(self, req: LedgerTransactionRequest) -> UsageEvent:
        if req.amount_credits <= 0:
            raise ValueError("debit amount_credits must be positive")
        return self._apply_delta(
            req.account_id,
            -req.amount_credits,
            req.model_id,
            req.description or "usage-debit",
            event_type="debit",
            idempotency_key=req.idempotency_key,
        )

    def refund(self, req: LedgerTransactionRequest) -> UsageEvent:
        """Credit an account back for a failed or cancelled AI invocation."""
        if req.amount_credits <= 0:
            raise ValueError("refund amount_credits must be positive")
        return self._apply_delta(
            req.account_id,
            req.amount_credits,
            req.model_id,
            req.description or "refund",
            event_type="refund",
            idempotency_key=req.idempotency_key,
        )

    def _apply_delta(
        self,
        account_id: str,
        delta: int,
        model_id: str,
        description: str,
        event_type: str = "ledger",
        idempotency_key: Optional[str] = None,
    ) -> UsageEvent:
        now = _utc_now()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            if idempotency_key is not None:
                existing = conn.execute(
                    "SELECT * FROM usage_events WHERE account_id = ? AND idempotency_key = ?",
                    (account_id, idempotency_key),
                ).fetchone()
                if existing is not None:
                    conn.execute("ROLLBACK;")
                    return self._row_to_event(existing)

            row = conn.execute(
                "SELECT balance_credits, reserved_credits FROM credit_balances WHERE account_id = ?",
                (account_id,),
            ).fetchone()
            current = int(row["balance_credits"]) if row is not None else 0
            reserved = int(row["reserved_credits"]) if row is not None else 0
            available = current - reserved

            if delta < 0:
                needed = -delta
                if available < needed:
                    conn.execute("ROLLBACK;")
                    raise InsufficientCreditsError(
                        f"Insufficient credits for '{account_id}': {available} < {needed}"
                    )
                self._check_quota(conn, account_id, needed, now)

            new_balance = current + delta
            conn.execute(
                """
                INSERT INTO credit_balances (account_id, balance_credits, reserved_credits, updated_at)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(account_id) DO UPDATE SET
                    balance_credits = excluded.balance_credits,
                    updated_at = excluded.updated_at
                """,
                (account_id, new_balance, reserved, now),
            )
            cur = conn.execute(
                """
                INSERT INTO usage_events (
                    account_id, delta_credits, balance_after, model_id,
                    description, event_type, idempotency_key, created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (account_id, delta, new_balance, model_id, description, event_type, idempotency_key, now),
            )
            event_id = int(cur.lastrowid)
            conn.execute("COMMIT;")
            return UsageEvent(
                id=event_id,
                account_id=account_id,
                delta_credits=delta,
                balance_after=new_balance,
                model_id=model_id,
                description=description,
                event_type=event_type,
                idempotency_key=idempotency_key,
                created_at=now,
            )
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def reserve(self, req: ReservationRequest) -> ReservationRecord:
        """Atomically hold credits before executing an AI/GPU workload."""
        if req.amount_credits <= 0:
            raise ValueError("reserve amount_credits must be positive")
        now = _utc_now()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            if req.idempotency_key is not None:
                existing = conn.execute(
                    "SELECT * FROM credit_reservations WHERE account_id = ? AND idempotency_key = ?",
                    (req.account_id, req.idempotency_key),
                ).fetchone()
                if existing is not None:
                    conn.execute("ROLLBACK;")
                    return self._row_to_reservation(existing)

            row = conn.execute(
                "SELECT balance_credits, reserved_credits FROM credit_balances WHERE account_id = ?",
                (req.account_id,),
            ).fetchone()
            current = int(row["balance_credits"]) if row is not None else 0
            reserved = int(row["reserved_credits"]) if row is not None else 0
            available = current - reserved
            if available < req.amount_credits:
                conn.execute("ROLLBACK;")
                raise InsufficientCreditsError(
                    f"Insufficient available credits for '{req.account_id}': {available} < {req.amount_credits}"
                )
            self._check_quota(conn, req.account_id, req.amount_credits, now)

            new_reserved = reserved + req.amount_credits
            conn.execute(
                """
                UPDATE credit_balances
                SET reserved_credits = ?, updated_at = ?
                WHERE account_id = ?
                """,
                (new_reserved, now, req.account_id),
            )
            res_id = f"res_{uuid.uuid4().hex[:16]}"
            conn.execute(
                """
                INSERT INTO credit_reservations (
                    reservation_id, account_id, reserved_credits, captured_credits,
                    status, model_id, description, idempotency_key, created_at, updated_at
                )
                VALUES (?, ?, ?, 0, 'active', ?, ?, ?, ?, ?)
                """,
                (
                    res_id,
                    req.account_id,
                    req.amount_credits,
                    req.model_id,
                    req.description or "reservation",
                    req.idempotency_key,
                    now,
                    now,
                ),
            )
            conn.execute("COMMIT;")
            return ReservationRecord(
                reservation_id=res_id,
                account_id=req.account_id,
                reserved_credits=req.amount_credits,
                captured_credits=0,
                status="active",
                model_id=req.model_id,
                description=req.description or "reservation",
                created_at=now,
                updated_at=now,
            )
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def capture(self, req: CaptureReservationRequest) -> ReservationRecord:
        """Finalize an active reservation by debiting actual_credits and releasing the hold."""
        now = _utc_now()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            rrow = conn.execute(
                "SELECT * FROM credit_reservations WHERE reservation_id = ?",
                (req.reservation_id,),
            ).fetchone()
            if rrow is None:
                conn.execute("ROLLBACK;")
                raise KeyError(f"Reservation '{req.reservation_id}' not found")
            if rrow["status"] != "active":
                conn.execute("ROLLBACK;")
                raise ValueError(f"Reservation '{req.reservation_id}' is already {rrow['status']}")

            held = int(rrow["reserved_credits"])
            actual = held if req.actual_credits is None else req.actual_credits
            if actual < 0 or actual > held:
                conn.execute("ROLLBACK;")
                raise ValueError(f"actual_credits ({actual}) must be between 0 and {held}")

            account_id = rrow["account_id"]
            brow = conn.execute(
                "SELECT balance_credits, reserved_credits FROM credit_balances WHERE account_id = ?",
                (account_id,),
            ).fetchone()
            current_bal = int(brow["balance_credits"])
            current_res = int(brow["reserved_credits"])
            new_bal = current_bal - actual
            new_res = max(0, current_res - held)

            conn.execute(
                """
                UPDATE credit_balances
                SET balance_credits = ?, reserved_credits = ?, updated_at = ?
                WHERE account_id = ?
                """,
                (new_bal, new_res, now, account_id),
            )
            if actual > 0:
                conn.execute(
                    """
                    INSERT INTO usage_events (
                        account_id, delta_credits, balance_after, model_id,
                        description, event_type, idempotency_key, created_at
                    )
                    VALUES (?, ?, ?, ?, ?, 'capture', ?, ?)
                    """,
                    (
                        account_id,
                        -actual,
                        new_bal,
                        rrow["model_id"],
                        req.description or f"capture:{req.reservation_id}",
                        f"capture:{req.reservation_id}",
                        now,
                    ),
                )

            conn.execute(
                """
                UPDATE credit_reservations
                SET captured_credits = ?, status = 'captured', updated_at = ?
                WHERE reservation_id = ?
                """,
                (actual, now, req.reservation_id),
            )
            updated = conn.execute(
                "SELECT * FROM credit_reservations WHERE reservation_id = ?",
                (req.reservation_id,),
            ).fetchone()
            conn.execute("COMMIT;")
            return self._row_to_reservation(updated)
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def release(self, req: ReleaseReservationRequest) -> ReservationRecord:
        """Release an active reservation hold without debiting any credits."""
        now = _utc_now()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            rrow = conn.execute(
                "SELECT * FROM credit_reservations WHERE reservation_id = ?",
                (req.reservation_id,),
            ).fetchone()
            if rrow is None:
                conn.execute("ROLLBACK;")
                raise KeyError(f"Reservation '{req.reservation_id}' not found")
            if rrow["status"] != "active":
                conn.execute("ROLLBACK;")
                raise ValueError(f"Reservation '{req.reservation_id}' is already {rrow['status']}")

            held = int(rrow["reserved_credits"])
            account_id = rrow["account_id"]
            brow = conn.execute(
                "SELECT reserved_credits FROM credit_balances WHERE account_id = ?",
                (account_id,),
            ).fetchone()
            current_res = int(brow["reserved_credits"]) if brow is not None else 0
            new_res = max(0, current_res - held)

            conn.execute(
                "UPDATE credit_balances SET reserved_credits = ?, updated_at = ? WHERE account_id = ?",
                (new_res, now, account_id),
            )
            conn.execute(
                """
                UPDATE credit_reservations
                SET status = 'released', description = ?, updated_at = ?
                WHERE reservation_id = ?
                """,
                (req.description or rrow["description"], now, req.reservation_id),
            )
            updated = conn.execute(
                "SELECT * FROM credit_reservations WHERE reservation_id = ?",
                (req.reservation_id,),
            ).fetchone()
            conn.execute("COMMIT;")
            return self._row_to_reservation(updated)
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def transfer(self, req: TransferRequest) -> TransferResult:
        """Atomically transfer credits from one account to another."""
        if req.amount_credits <= 0:
            raise ValueError("transfer amount_credits must be positive")
        if req.from_account_id == req.to_account_id:
            raise ValueError("from_account_id and to_account_id must be different")

        now = _utc_now()
        out_idem = f"{req.idempotency_key}:out" if req.idempotency_key else None
        in_idem = f"{req.idempotency_key}:in" if req.idempotency_key else None
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            if out_idem is not None and in_idem is not None:
                ev_out = conn.execute(
                    "SELECT * FROM usage_events WHERE account_id = ? AND idempotency_key = ?",
                    (req.from_account_id, out_idem),
                ).fetchone()
                ev_in = conn.execute(
                    "SELECT * FROM usage_events WHERE account_id = ? AND idempotency_key = ?",
                    (req.to_account_id, in_idem),
                ).fetchone()
                if ev_out is not None and ev_in is not None:
                    conn.execute("ROLLBACK;")
                    return TransferResult(
                        from_event=self._row_to_event(ev_out),
                        to_event=self._row_to_event(ev_in),
                    )

            src = conn.execute(
                "SELECT balance_credits, reserved_credits FROM credit_balances WHERE account_id = ?",
                (req.from_account_id,),
            ).fetchone()
            src_bal = int(src["balance_credits"]) if src is not None else 0
            src_res = int(src["reserved_credits"]) if src is not None else 0
            src_avail = src_bal - src_res
            if src_avail < req.amount_credits:
                conn.execute("ROLLBACK;")
                raise InsufficientCreditsError(
                    f"Insufficient credits for '{req.from_account_id}': {src_avail} < {req.amount_credits}"
                )

            dst = conn.execute(
                "SELECT balance_credits, reserved_credits FROM credit_balances WHERE account_id = ?",
                (req.to_account_id,),
            ).fetchone()
            dst_bal = int(dst["balance_credits"]) if dst is not None else 0
            dst_res = int(dst["reserved_credits"]) if dst is not None else 0

            new_src_bal = src_bal - req.amount_credits
            new_dst_bal = dst_bal + req.amount_credits
            desc = req.description or f"transfer:{req.from_account_id}->{req.to_account_id}"

            conn.execute(
                """
                INSERT INTO credit_balances (account_id, balance_credits, reserved_credits, updated_at)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(account_id) DO UPDATE SET
                    balance_credits = excluded.balance_credits,
                    updated_at = excluded.updated_at
                """,
                (req.from_account_id, new_src_bal, src_res, now),
            )
            conn.execute(
                """
                INSERT INTO credit_balances (account_id, balance_credits, reserved_credits, updated_at)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(account_id) DO UPDATE SET
                    balance_credits = excluded.balance_credits,
                    updated_at = excluded.updated_at
                """,
                (req.to_account_id, new_dst_bal, dst_res, now),
            )

            cur_out = conn.execute(
                """
                INSERT INTO usage_events (
                    account_id, delta_credits, balance_after, model_id,
                    description, event_type, idempotency_key, created_at
                )
                VALUES (?, ?, ?, 'transfer', ?, 'transfer_out', ?, ?)
                """,
                (req.from_account_id, -req.amount_credits, new_src_bal, desc, out_idem, now),
            )
            cur_in = conn.execute(
                """
                INSERT INTO usage_events (
                    account_id, delta_credits, balance_after, model_id,
                    description, event_type, idempotency_key, created_at
                )
                VALUES (?, ?, ?, 'transfer', ?, 'transfer_in', ?, ?)
                """,
                (req.to_account_id, req.amount_credits, new_dst_bal, desc, in_idem, now),
            )
            out_id = int(cur_out.lastrowid)
            in_id = int(cur_in.lastrowid)
            conn.execute("COMMIT;")
            return TransferResult(
                from_event=UsageEvent(
                    id=out_id,
                    account_id=req.from_account_id,
                    delta_credits=-req.amount_credits,
                    balance_after=new_src_bal,
                    model_id="transfer",
                    description=desc,
                    event_type="transfer_out",
                    idempotency_key=out_idem,
                    created_at=now,
                ),
                to_event=UsageEvent(
                    id=in_id,
                    account_id=req.to_account_id,
                    delta_credits=req.amount_credits,
                    balance_after=new_dst_bal,
                    model_id="transfer",
                    description=desc,
                    event_type="transfer_in",
                    idempotency_key=in_idem,
                    created_at=now,
                ),
            )
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def set_quota(self, account_id: str, req: QuotaUpdateRequest) -> AccountQuota:
        if req.daily_limit_credits is not None and req.daily_limit_credits < 0:
            raise ValueError("daily_limit_credits cannot be negative")
        if req.monthly_limit_credits is not None and req.monthly_limit_credits < 0:
            raise ValueError("monthly_limit_credits cannot be negative")
        if req.low_balance_threshold < 0:
            raise ValueError("low_balance_threshold cannot be negative")

        now = _utc_now()
        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            conn.execute(
                """
                INSERT INTO account_quotas (
                    account_id, daily_limit_credits, monthly_limit_credits,
                    low_balance_threshold, updated_at
                )
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(account_id) DO UPDATE SET
                    daily_limit_credits = excluded.daily_limit_credits,
                    monthly_limit_credits = excluded.monthly_limit_credits,
                    low_balance_threshold = excluded.low_balance_threshold,
                    updated_at = excluded.updated_at
                """,
                (
                    account_id,
                    req.daily_limit_credits,
                    req.monthly_limit_credits,
                    req.low_balance_threshold,
                    now,
                ),
            )
            conn.execute("COMMIT;")
            return AccountQuota(
                account_id=account_id,
                daily_limit_credits=req.daily_limit_credits,
                monthly_limit_credits=req.monthly_limit_credits,
                low_balance_threshold=req.low_balance_threshold,
                updated_at=now,
            )
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def get_quota(self, account_id: str) -> AccountQuota:
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT * FROM account_quotas WHERE account_id = ?",
                (account_id,),
            ).fetchone()
            if row is None:
                return AccountQuota(account_id=account_id, updated_at=_utc_now())
            return AccountQuota(
                account_id=row["account_id"],
                daily_limit_credits=row["daily_limit_credits"],
                monthly_limit_credits=row["monthly_limit_credits"],
                low_balance_threshold=int(row["low_balance_threshold"]),
                updated_at=row["updated_at"],
            )
        finally:
            conn.close()

    def get_usage_summary(self, account_id: str) -> UsageSummaryResponse:
        """Aggregate balance, spend totals, low-balance alert, and per-model breakdown."""
        now = _utc_now()
        bal = self.get_balance(account_id)
        quota = self.get_quota(account_id)
        conn = self._connect()
        try:
            agg = conn.execute(
                """
                SELECT
                    COALESCE(SUM(CASE WHEN delta_credits > 0 AND event_type != 'refund' THEN delta_credits ELSE 0 END), 0) AS topped_up,
                    COALESCE(SUM(CASE WHEN delta_credits < 0 THEN -delta_credits ELSE 0 END), 0) AS debited,
                    COALESCE(SUM(CASE WHEN event_type = 'refund' THEN delta_credits ELSE 0 END), 0) AS refunded
                FROM usage_events
                WHERE account_id = ?
                """,
                (account_id,),
            ).fetchone()
            daily_spent = self._spent_since(conn, account_id, _day_prefix(now))
            monthly_spent = self._spent_since(conn, account_id, _month_prefix(now))
            model_rows = conn.execute(
                """
                SELECT model_id, COALESCE(SUM(-delta_credits), 0) AS total_debited, COUNT(*) AS cnt
                FROM usage_events
                WHERE account_id = ? AND delta_credits < 0
                GROUP BY model_id
                ORDER BY total_debited DESC
                """,
                (account_id,),
            ).fetchall()
            by_model = [
                ModelUsageBreakdown(
                    model_id=r["model_id"],
                    total_debited_credits=int(r["total_debited"]),
                    event_count=int(r["cnt"]),
                )
                for r in model_rows
            ]
            return UsageSummaryResponse(
                account_id=account_id,
                balance_credits=bal.balance_credits,
                reserved_credits=bal.reserved_credits,
                available_credits=bal.available_credits,
                total_topped_up=int(agg["topped_up"]),
                total_debited=int(agg["debited"]),
                total_refunded=int(agg["refunded"]),
                daily_spent=daily_spent,
                monthly_spent=monthly_spent,
                low_balance_alert=bal.available_credits <= quota.low_balance_threshold,
                by_model=by_model,
            )
        finally:
            conn.close()

    def list_events(
        self,
        account_id: str,
        limit: int = 50,
        model_id: Optional[str] = None,
        event_type: Optional[str] = None,
    ) -> List[UsageEvent]:
        conn = self._connect()
        try:
            clauses = ["account_id = ?"]
            params: list[object] = [account_id]
            if model_id is not None:
                clauses.append("model_id = ?")
                params.append(model_id)
            if event_type is not None:
                clauses.append("event_type = ?")
                params.append(event_type)
            params.append(limit)
            where_sql = " AND ".join(clauses)
            rows = conn.execute(
                f"""
                SELECT id, account_id, delta_credits, balance_after, model_id,
                       description, event_type, idempotency_key, created_at
                FROM usage_events
                WHERE {where_sql}
                ORDER BY id DESC
                LIMIT ?
                """,
                tuple(params),
            ).fetchall()
            return [self._row_to_event(r) for r in rows]
        finally:
            conn.close()


_default_ledger: CreditLedger | None = None


def get_default_ledger() -> CreditLedger:
    global _default_ledger
    if _default_ledger is None:
        db_override = os.environ.get("AI_CREDITS_DB_PATH")
        _default_ledger = CreditLedger(db_override)
    return _default_ledger


def get_health() -> CreditsHealthStatus:
    """Return service health metadata for ai-credits."""
    return CreditsHealthStatus()
