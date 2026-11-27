"""FastAPI public router for @workspace/watermark-qr."""

from fastapi import APIRouter, HTTPException
from internal.engine import compute_qr_spec, compute_watermark_placement
from internal.models import (
    QRSpecRequest,
    QRSpecResult,
    WatermarkPlacement,
    WatermarkRequest,
)

router = APIRouter(prefix="/api/watermark-qr", tags=["watermark-qr"])


@router.post("/watermark-filter", response_model=WatermarkPlacement)
async def build_watermark_filter(req: WatermarkRequest) -> WatermarkPlacement:
    """Compute watermark placement coordinates and FFmpeg overlay filter."""
    return compute_watermark_placement(req)


@router.post("/qr-spec", response_model=QRSpecResult)
async def build_qr_spec(req: QRSpecRequest) -> QRSpecResult:
    """Format QR payload and calculate matrix/pixel specifications."""
    try:
        return compute_qr_spec(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
