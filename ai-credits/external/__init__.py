"""Public facade for workspace-ai-credits."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    CreditLedger,
    InsufficientCreditsError,
    QuotaExceededError,
    estimate_cost,
    estimate_gpu_cost,
    get_default_ledger,
    get_health,
    list_model_pricing,
    register_model_pricing,
)
from internal.models import (  # noqa: E402
    AccountQuota,
    CaptureReservationRequest,
    CostEstimateRequest,
    CostEstimateResult,
    CreditBalance,
    CreditsHealthStatus,
    GpuEstimateRequest,
    GpuEstimateResult,
    LedgerHistoryResponse,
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
from external.routes import router  # noqa: E402

__all__ = [
    "AccountQuota",
    "CaptureReservationRequest",
    "CostEstimateRequest",
    "CostEstimateResult",
    "CreditBalance",
    "CreditLedger",
    "CreditsHealthStatus",
    "GpuEstimateRequest",
    "GpuEstimateResult",
    "InsufficientCreditsError",
    "LedgerHistoryResponse",
    "LedgerTransactionRequest",
    "ModelPricing",
    "ModelUsageBreakdown",
    "QuotaExceededError",
    "QuotaUpdateRequest",
    "ReleaseReservationRequest",
    "ReservationRecord",
    "ReservationRequest",
    "TransferRequest",
    "TransferResult",
    "UsageEvent",
    "UsageSummaryResponse",
    "estimate_cost",
    "estimate_gpu_cost",
    "get_default_ledger",
    "get_health",
    "list_model_pricing",
    "register_model_pricing",
    "router",
]
