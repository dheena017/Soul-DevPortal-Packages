"""Isolated internal unit tests for ai-credits."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    CreditLedger,
    InsufficientCreditsError,
    QuotaExceededError,
    estimate_cost,
    estimate_gpu_cost,
    list_model_pricing,
    register_model_pricing,
)
from internal.models import (
    CaptureReservationRequest,
    CostEstimateRequest,
    GpuEstimateRequest,
    LedgerTransactionRequest,
    ModelPricing,
    QuotaUpdateRequest,
    ReleaseReservationRequest,
    ReservationRequest,
    TransferRequest,
)


def test_cost_estimator() -> None:
    est = estimate_cost(
        CostEstimateRequest(model_id="gemini-2.5-pro", input_tokens=2000, output_tokens=1000)
    )
    assert est.estimated_usd > 0
    assert est.estimated_credits == 8

    gpu_est = estimate_gpu_cost(GpuEstimateRequest(gpu_tier="a100", seconds=10.0))
    assert gpu_est.estimated_usd == 0.0095
    assert gpu_est.estimated_credits == 10

    custom = register_model_pricing(
        ModelPricing(model_id="custom-llm", input_per_1k_usd=0.002, output_per_1k_usd=0.004)
    )
    assert custom.model_id == "custom-llm"
    assert any(p.model_id == "custom-llm" for p in list_model_pricing())


def test_sqlite_wal_ledger_atomic_debit_and_idempotency() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        ledger = CreditLedger(Path(tmp) / "credits.db")
        ev1 = ledger.top_up(
            LedgerTransactionRequest(
                account_id="acct-1", amount_credits=500, idempotency_key="top-1"
            )
        )
        assert ev1.balance_after == 500

        # Idempotent retry returns the same event without double-crediting
        ev1_retry = ledger.top_up(
            LedgerTransactionRequest(
                account_id="acct-1", amount_credits=500, idempotency_key="top-1"
            )
        )
        assert ev1_retry.id == ev1.id
        assert ledger.get_balance("acct-1").balance_credits == 500

        ev2 = ledger.debit(
            LedgerTransactionRequest(
                account_id="acct-1", amount_credits=120, model_id="gemini-2.5-flash"
            )
        )
        assert ev2.balance_after == 380
        assert ledger.get_balance("acct-1").balance_credits == 380

        try:
            ledger.debit(LedgerTransactionRequest(account_id="acct-1", amount_credits=1000))
            raise AssertionError("Expected InsufficientCreditsError on overdraft")
        except InsufficientCreditsError as exc:
            assert "Insufficient credits" in str(exc)
        assert ledger.get_balance("acct-1").balance_credits == 380
        assert len(ledger.list_events("acct-1")) == 2


def test_reservations_refund_transfer_and_quotas() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        ledger = CreditLedger(Path(tmp) / "credits.db")
        ledger.top_up(LedgerTransactionRequest(account_id="org", amount_credits=1000))

        # Transfer 400 to user-1
        tx = ledger.transfer(
            TransferRequest(
                from_account_id="org",
                to_account_id="user-1",
                amount_credits=400,
                idempotency_key="xfer-1",
            )
        )
        assert tx.from_event.balance_after == 600
        assert tx.to_event.balance_after == 400

        # Reserve 150, capture 90 -> balance 310, available 310
        res = ledger.reserve(
            ReservationRequest(account_id="user-1", amount_credits=150, model_id="gpt-4o")
        )
        bal_mid = ledger.get_balance("user-1")
        assert bal_mid.balance_credits == 400
        assert bal_mid.reserved_credits == 150
        assert bal_mid.available_credits == 250

        cap = ledger.capture(
            CaptureReservationRequest(reservation_id=res.reservation_id, actual_credits=90)
        )
        assert cap.status == "captured"
        assert cap.captured_credits == 90
        bal_after = ledger.get_balance("user-1")
        assert bal_after.balance_credits == 310
        assert bal_after.reserved_credits == 0
        assert bal_after.available_credits == 310

        # Reserve and release without debiting
        res2 = ledger.reserve(ReservationRequest(account_id="user-1", amount_credits=100))
        rel = ledger.release(ReleaseReservationRequest(reservation_id=res2.reservation_id))
        assert rel.status == "released"
        assert ledger.get_balance("user-1").available_credits == 310

        # Refund 20
        ref = ledger.refund(
            LedgerTransactionRequest(account_id="user-1", amount_credits=20, model_id="gpt-4o")
        )
        assert ref.balance_after == 330

        # Daily quota enforcement
        ledger.set_quota("user-1", QuotaUpdateRequest(daily_limit_credits=100, low_balance_threshold=50))
        try:
            ledger.debit(LedgerTransactionRequest(account_id="user-1", amount_credits=50))
            raise AssertionError("Expected QuotaExceededError")
        except QuotaExceededError:
            pass

        summary = ledger.get_usage_summary("user-1")
        assert summary.balance_credits == 330
        assert summary.total_debited == 90
        assert summary.total_refunded == 20
        assert summary.low_balance_alert is False
        assert summary.by_model[0].model_id == "gpt-4o"


if __name__ == "__main__":
    test_cost_estimator()
    test_sqlite_wal_ledger_atomic_debit_and_idempotency()
    test_reservations_refund_transfer_and_quotas()
    print("OK internal: ai-credits")
