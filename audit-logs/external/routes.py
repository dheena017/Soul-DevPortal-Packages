"""FastAPI public router for @workspace/audit-logs."""

from typing import Optional
from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
from internal.engine import get_default_logger, get_health
from internal.models import (
    AuditEventInput,
    AuditHealthStatus,
    AuditQueryResult,
    AuditRecord,
    ChainVerifyResult,
)

router = APIRouter(prefix="/api/audit-logs", tags=["audit-logs"])


@router.get("/health", response_model=AuditHealthStatus)
async def health_check() -> AuditHealthStatus:
    """Report audit-logs service status."""
    return get_health()


@router.post("/events", response_model=AuditRecord)
async def append_event_endpoint(event: AuditEventInput) -> AuditRecord:
    """Mask PII/secrets and append an immutable audit log record."""
    return get_default_logger().append(event)


@router.get("/events", response_model=AuditQueryResult)
async def query_events_endpoint(actor: Optional[str] = None, limit: int = 50) -> AuditQueryResult:
    """Query recent audit log records."""
    return get_default_logger().query(actor=actor, limit=limit)


@router.get("/verify-chain", response_model=ChainVerifyResult)
async def verify_chain_endpoint() -> ChainVerifyResult:
    """Verify cryptographic hash chain integrity of stored audit logs."""
    return get_default_logger().verify_chain()


@router.get("/export", response_class=PlainTextResponse)
async def export_ndjson_endpoint(limit: int = 500) -> PlainTextResponse:
    """Export immutable audit logs as NDJSON for compliance archiving."""
    return PlainTextResponse(get_default_logger().export_ndjson(limit=limit), media_type="application/x-ndjson")
