"""Core immutable SQLite WAL audit logger with PII masking and hash chaining."""

import hashlib
import json
import os
import re
import sqlite3
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional
from .models import (
    AuditEventInput,
    AuditHealthStatus,
    AuditQueryResult,
    AuditRecord,
    ChainVerifyResult,
)

_SENSITIVE_KEYS = {"api_key", "apikey", "password", "passwd", "bearer", "jwt", "token", "secret"}
_BEARER_RE = re.compile(r"(?i)(bearer\s+)[A-Za-z0-9._~+/=-]+")
_JWT_RE = re.compile(r"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b")
_APIKEY_RE = re.compile(r"\b(sk|pk|api|key)[_-][A-Za-z0-9]{12,}\b")


def mask_sensitive_string(text: str) -> str:
    """Redact Bearer tokens, JWTs, and API key patterns from arbitrary text."""
    text = _BEARER_RE.sub(r"\1[REDACTED]", text)
    text = _JWT_RE.sub("[REDACTED_JWT]", text)
    text = _APIKEY_RE.sub("[REDACTED_KEY]", text)
    return text


def mask_pii_dict(data: Any) -> Any:
    """Recursively mask sensitive keys and token/JWT strings in metadata dicts."""
    if isinstance(data, dict):
        masked: Dict[str, Any] = {}
        for k, v in data.items():
            if k.strip().lower() in _SENSITIVE_KEYS:
                masked[k] = "[REDACTED]"
            else:
                masked[k] = mask_pii_dict(v)
        return masked
    if isinstance(data, list):
        return [mask_pii_dict(item) for item in data]
    if isinstance(data, str):
        return mask_sensitive_string(data)
    return data


def _compute_record_hash(
    timestamp: str,
    actor: str,
    action: str,
    resource: str,
    status: str,
    metadata_json: str,
    ip_address: Optional[str],
    prev_hash: str,
) -> str:
    canonical = "|".join(
        [timestamp, actor, action, resource, status, metadata_json, ip_address or "", prev_hash]
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


class AuditLogger:
    """Append-only SQLite WAL audit log with SHA-256 hash chaining."""

    def __init__(self, db_path: str | Path | None = None) -> None:
        if db_path is None:
            db_path = Path(tempfile.gettempdir()) / "soul_devportal_audit_logs.db"
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path), isolation_level=None, timeout=10.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        return conn

    def _init_schema(self) -> None:
        conn = self._connect()
        try:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS audit_events (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    actor TEXT NOT NULL,
                    action TEXT NOT NULL,
                    resource TEXT NOT NULL,
                    status TEXT NOT NULL,
                    metadata_json TEXT NOT NULL,
                    ip_address TEXT,
                    prev_hash TEXT NOT NULL,
                    record_hash TEXT NOT NULL
                );
                """
            )
            conn.execute(
                """
                CREATE TRIGGER IF NOT EXISTS prevent_audit_update
                BEFORE UPDATE ON audit_events
                BEGIN
                    SELECT RAISE(ABORT, 'audit_events is immutable');
                END;
                """
            )
            conn.execute(
                """
                CREATE TRIGGER IF NOT EXISTS prevent_audit_delete
                BEFORE DELETE ON audit_events
                BEGIN
                    SELECT RAISE(ABORT, 'audit_events is immutable');
                END;
                """
            )
        finally:
            conn.close()

    def append(self, event: AuditEventInput) -> AuditRecord:
        """Mask PII/secrets and append an immutable hash-chained audit record."""
        ts = datetime.now(timezone.utc).isoformat()
        masked_meta = mask_pii_dict(event.metadata)
        meta_json = json.dumps(masked_meta, sort_keys=True, separators=(",", ":"))
        actor = mask_sensitive_string(event.actor)
        resource = mask_sensitive_string(event.resource)

        conn = self._connect()
        try:
            conn.execute("BEGIN IMMEDIATE;")
            last = conn.execute(
                "SELECT record_hash FROM audit_events ORDER BY id DESC LIMIT 1"
            ).fetchone()
            prev_hash = last["record_hash"] if last is not None else "0" * 64
            rec_hash = _compute_record_hash(
                ts, actor, event.action, resource, event.status, meta_json, event.ip_address, prev_hash
            )
            cur = conn.execute(
                """
                INSERT INTO audit_events
                    (timestamp, actor, action, resource, status, metadata_json, ip_address, prev_hash, record_hash)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (ts, actor, event.action, resource, event.status, meta_json, event.ip_address, prev_hash, rec_hash),
            )
            rec_id = int(cur.lastrowid)
            conn.execute("COMMIT;")
            return AuditRecord(
                id=rec_id,
                timestamp=ts,
                actor=actor,
                action=event.action,
                resource=resource,
                status=event.status,
                metadata=masked_meta,
                ip_address=event.ip_address,
                prev_hash=prev_hash,
                record_hash=rec_hash,
            )
        except Exception:
            if conn.in_transaction:
                conn.execute("ROLLBACK;")
            raise
        finally:
            conn.close()

    def query(self, actor: Optional[str] = None, limit: int = 50) -> AuditQueryResult:
        conn = self._connect()
        try:
            if actor:
                rows = conn.execute(
                    "SELECT * FROM audit_events WHERE actor = ? ORDER BY id DESC LIMIT ?",
                    (actor, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT * FROM audit_events ORDER BY id DESC LIMIT ?",
                    (limit,),
                ).fetchall()
            records = [
                AuditRecord(
                    id=int(r["id"]),
                    timestamp=r["timestamp"],
                    actor=r["actor"],
                    action=r["action"],
                    resource=r["resource"],
                    status=r["status"],
                    metadata=json.loads(r["metadata_json"]),
                    ip_address=r["ip_address"],
                    prev_hash=r["prev_hash"],
                    record_hash=r["record_hash"],
                )
                for r in rows
            ]
            return AuditQueryResult(total=len(records), records=records)
        finally:
            conn.close()

    def verify_chain(self) -> ChainVerifyResult:
        """Verify SHA-256 hash chain across all stored audit events."""
        conn = self._connect()
        try:
            rows = conn.execute("SELECT * FROM audit_events ORDER BY id ASC").fetchall()
            expected_prev = "0" * 64
            for r in rows:
                if r["prev_hash"] != expected_prev:
                    return ChainVerifyResult(valid=False, checked_records=len(rows), broken_at_id=int(r["id"]))
                recomputed = _compute_record_hash(
                    r["timestamp"],
                    r["actor"],
                    r["action"],
                    r["resource"],
                    r["status"],
                    r["metadata_json"],
                    r["ip_address"],
                    r["prev_hash"],
                )
                if recomputed != r["record_hash"]:
                    return ChainVerifyResult(valid=False, checked_records=len(rows), broken_at_id=int(r["id"]))
                expected_prev = r["record_hash"]
            return ChainVerifyResult(valid=True, checked_records=len(rows))
        finally:
            conn.close()

    def export_ndjson(self, limit: int = 500) -> str:
        """Export immutable audit records as newline-delimited JSON (NDJSON) for compliance."""
        res = self.query(limit=limit)
        return "\n".join(rec.model_dump_json() for rec in res.records)


_default_logger: AuditLogger | None = None


def get_default_logger() -> AuditLogger:
    global _default_logger
    if _default_logger is None:
        db_override = os.environ.get("AUDIT_LOGS_DB_PATH")
        _default_logger = AuditLogger(db_override)
    return _default_logger


def get_health() -> AuditHealthStatus:
    """Return service health metadata for audit-logs."""
    return AuditHealthStatus()
