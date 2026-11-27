"""Pydantic schemas for ai-credits."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field


class CostEstimateRequest(BaseModel):
    model_id: str
    input_tokens: int
    output_tokens: int


class CostEstimateResult(BaseModel):
    model_id: str
    estimated_usd: float
    estimated_credits: int


class GpuEstimateRequest(BaseModel):
    gpu_tier: str
    seconds: float


class GpuEstimateResult(BaseModel):
    gpu_tier: str
    seconds: float
    estimated_usd: float
    estimated_credits: int


class ModelPricing(BaseModel):
    model_id: str
    input_per_1k_usd: float = 0.0
    output_per_1k_usd: float = 0.0
    gpu_per_second_usd: float = 0.0
    kind: Literal["token", "gpu"] = "token"


class CreditBalance(BaseModel):
    account_id: str
    balance_credits: int
    reserved_credits: int = 0
    available_credits: int = 0
    updated_at: str


class LedgerTransactionRequest(BaseModel):
    account_id: str
    amount_credits: int
    model_id: str = "manual"
    description: str = ""
    idempotency_key: Optional[str] = None


class UsageEvent(BaseModel):
    id: int
    account_id: str
    delta_credits: int
    balance_after: int
    model_id: str
    description: str
    event_type: str = "ledger"
    idempotency_key: Optional[str] = None
    created_at: str


class LedgerHistoryResponse(BaseModel):
    account_id: str
    balance_credits: int
    reserved_credits: int = 0
    available_credits: int = 0
    events: List[UsageEvent] = Field(default_factory=list)


class ReservationRequest(BaseModel):
    account_id: str
    amount_credits: int
    model_id: str = "reserved"
    description: str = ""
    idempotency_key: Optional[str] = None


class ReservationRecord(BaseModel):
    reservation_id: str
    account_id: str
    reserved_credits: int
    captured_credits: int = 0
    status: Literal["active", "captured", "released"] = "active"
    model_id: str = "reserved"
    description: str = ""
    created_at: str
    updated_at: str


class CaptureReservationRequest(BaseModel):
    reservation_id: str
    actual_credits: Optional[int] = None
    description: str = ""


class ReleaseReservationRequest(BaseModel):
    reservation_id: str
    description: str = ""


class TransferRequest(BaseModel):
    from_account_id: str
    to_account_id: str
    amount_credits: int
    description: str = ""
    idempotency_key: Optional[str] = None


class TransferResult(BaseModel):
    from_event: UsageEvent
    to_event: UsageEvent


class QuotaUpdateRequest(BaseModel):
    daily_limit_credits: Optional[int] = None
    monthly_limit_credits: Optional[int] = None
    low_balance_threshold: int = 100


class AccountQuota(BaseModel):
    account_id: str
    daily_limit_credits: Optional[int] = None
    monthly_limit_credits: Optional[int] = None
    low_balance_threshold: int = 100
    updated_at: str


class ModelUsageBreakdown(BaseModel):
    model_id: str
    total_debited_credits: int
    event_count: int


class UsageSummaryResponse(BaseModel):
    account_id: str
    balance_credits: int
    reserved_credits: int
    available_credits: int
    total_topped_up: int
    total_debited: int
    total_refunded: int
    daily_spent: int
    monthly_spent: int
    low_balance_alert: bool
    by_model: List[ModelUsageBreakdown] = Field(default_factory=list)


class CreditsHealthStatus(BaseModel):
    package: str = "ai-credits"
    domain: str = "12. Security, Auth & Billing"
    status: Literal["ok"] = "ok"
    storage: str = "sqlite-wal"
