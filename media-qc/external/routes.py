"""FastAPI public router for @workspace/media-qc."""

from fastapi import APIRouter
from internal.engine import get_health, inspect_media_qc
from internal.models import MediaProbeInput, MediaQCHealthStatus, MediaQCReport

router = APIRouter(prefix="/api/media-qc", tags=["media-qc"])


@router.get("/health", response_model=MediaQCHealthStatus)
async def health_check() -> MediaQCHealthStatus:
    """Report media-qc service status."""
    return get_health()


@router.post("/inspect", response_model=MediaQCReport)
async def inspect_endpoint(probe: MediaProbeInput) -> MediaQCReport:
    """Run broadcast and streaming QC checks on a media probe payload."""
    return inspect_media_qc(probe)
