"""FastAPI public router for @workspace/core."""

from fastapi import APIRouter
from internal.engine import build_capability_report
from internal.models import CapabilityReport

router = APIRouter(prefix="/api/core", tags=["core"])


@router.get("/health", response_model=CapabilityReport)
async def health_check() -> CapabilityReport:
    """Report package readiness and installed optional engines."""
    return build_capability_report()
