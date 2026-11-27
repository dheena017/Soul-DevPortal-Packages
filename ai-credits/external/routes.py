"""FastAPI public router for @workspace/ai-credits."""

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query

from internal.engine import (
    InsufficientCreditsError,
    QuotaExceededError,
    estimate_cost,
    estimate_gpu_cost,
    get_default_ledger,
    get_health,
    list_model_pricing,
    register_model_pricing,
)
from internal.models import (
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
    QuotaUpdateRequest,
    ReleaseReservationRequest,
    ReservationRecord,
    ReservationRequest,
    TransferRequest,
    TransferResult,
    UsageEvent,
    UsageSummaryResponse,
)

router = APIRouter(prefix="/api/ai-credits", tags=["ai-credits"])


def _handle_ledger_error(exc: Exception) -> HTTPException:
    if isinstance(exc, InsufficientCreditsError):
        return HTTPException(status_code=402, detail=str(exc))
    if isinstance(exc, QuotaExceededError):
        return HTTPException(status_code=429, detail=str(exc))
    if isinstance(exc, KeyError):
        return HTTPException(status_code=404, detail=str(exc))
    return HTTPException(status_code=400, detail=str(exc))


@router.get("/health", response_model=CreditsHealthStatus)
async def health_check() -> CreditsHealthStatus:
    """Report ai-credits service status."""
    return get_health()


@router.get("/pricing", response_model=List[ModelPricing])
async def pricing_endpoint() -> List[ModelPricing]:
    """List configured token and GPU pricing entries."""
    return list_model_pricing()


@router.post("/pricing", response_model=ModelPricing)
async def register_pricing_endpoint(pricing: ModelPricing) -> ModelPricing:
    """Register or update token or GPU pricing."""
    try:
        return register_model_pricing(pricing)
    except ValueError as exc:
        raise _handle_ledger_error(exc) from exc


@router.post("/estimate", response_model=CostEstimateResult)
async def estimate_endpoint(req: CostEstimateRequest) -> CostEstimateResult:
    """Estimate USD and credit cost for token usage."""
    try:
        return estimate_cost(req)
    except ValueError as exc:
        raise _handle_ledger_error(exc) from exc


@router.post("/estimate-gpu", response_model=GpuEstimateResult)
async def estimate_gpu_endpoint(req: GpuEstimateRequest) -> GpuEstimateResult:
    """Estimate USD and credit cost for GPU/compute-second usage."""
    try:
        return estimate_gpu_cost(req)
    except ValueError as exc:
        raise _handle_ledger_error(exc) from exc


@router.get("/accounts", response_model=List[CreditBalance])
async def list_accounts_endpoint(limit: int = Query(100, ge=1, le=500)) -> List[CreditBalance]:
    """List accounts ordered by most recently updated."""
    return get_default_ledger().list_accounts(limit=limit)


@router.get("/balance/{account_id}", response_model=CreditBalance)
async def get_balance_endpoint(account_id: str) -> CreditBalance:
    """Get current credit balance for an account."""
    return get_default_ledger().get_balance(account_id)


@router.get("/history/{account_id}", response_model=LedgerHistoryResponse)
async def get_history_endpoint(
    account_id: str,
    limit: int = Query(50, ge=1, le=500),
    model_id: Optional[str] = None,
    event_type: Optional[str] = None,
) -> LedgerHistoryResponse:
    """Get balance and recent usage events for an account."""
    ledger = get_default_ledger()
    bal = ledger.get_balance(account_id)
    events = ledger.list_events(account_id, limit=limit, model_id=model_id, event_type=event_type)
    return LedgerHistoryResponse(
        account_id=account_id,
        balance_credits=bal.balance_credits,
        reserved_credits=bal.reserved_credits,
        available_credits=bal.available_credits,
        events=events,
    )


@router.get("/summary/{account_id}", response_model=UsageSummaryResponse)
async def get_summary_endpoint(account_id: str) -> UsageSummaryResponse:
    """Get aggregated usage totals, quota spend, and per-model breakdown."""
    return get_default_ledger().get_usage_summary(account_id)


@router.post("/top-up", response_model=UsageEvent)
async def top_up_endpoint(req: LedgerTransactionRequest) -> UsageEvent:
    """Atomically credit an account."""
    try:
        return get_default_ledger().top_up(req)
    except ValueError as exc:
        raise _handle_ledger_error(exc) from exc


@router.post("/debit", response_model=UsageEvent)
async def debit_endpoint(req: LedgerTransactionRequest) -> UsageEvent:
    """Atomically debit an account if sufficient credits exist."""
    try:
        return get_default_ledger().debit(req)
    except ValueError as exc:
        raise _handle_ledger_error(exc) from exc


@router.post("/refund", response_model=UsageEvent)
async def refund_endpoint(req: LedgerTransactionRequest) -> UsageEvent:
    """Atomically refund credits to an account."""
    try:
        return get_default_ledger().refund(req)
    except ValueError as exc:
        raise _handle_ledger_error(exc) from exc


@router.post("/reserve", response_model=ReservationRecord)
async def reserve_endpoint(req: ReservationRequest) -> ReservationRecord:
    """Atomically hold credits before executing an AI/GPU workload."""
    try:
        return get_default_ledger().reserve(req)
    except (ValueError, KeyError) as exc:
        raise _handle_ledger_error(exc) from exc


@router.post("/capture", response_model=ReservationRecord)
async def capture_endpoint(req: CaptureReservationRequest) -> ReservationRecord:
    """Capture actual credits from an active reservation and release any remainder."""
    try:
        return get_default_ledger().capture(req)
    except (ValueError, KeyError) as exc:
        raise _handle_ledger_error(exc) from exc


@router.post("/release", response_model=ReservationRecord)
async def release_endpoint(req: ReleaseReservationRequest) -> ReservationRecord:
    """Release an active reservation without debiting credits."""
    try:
        return get_default_ledger().release(req)
    except (ValueError, KeyError) as exc:
        raise _handle_ledger_error(exc) from exc


@router.post("/transfer", response_model=TransferResult)
async def transfer_endpoint(req: TransferRequest) -> TransferResult:
    """Atomically transfer credits between two accounts."""
    try:
        return get_default_ledger().transfer(req)
    except ValueError as exc:
        raise _handle_ledger_error(exc) from exc


@router.get("/quota/{account_id}", response_model=AccountQuota)
async def get_quota_endpoint(account_id: str) -> AccountQuota:
    """Get spending limits and low-balance threshold for an account."""
    return get_default_ledger().get_quota(account_id)


@router.put("/quota/{account_id}", response_model=AccountQuota)
async def set_quota_endpoint(account_id: str, req: QuotaUpdateRequest) -> AccountQuota:
    """Set spending limits and low-balance threshold for an account."""
    try:
        return get_default_ledger().set_quota(account_id, req)
    except ValueError as exc:
        raise _handle_ledger_error(exc) from exc
