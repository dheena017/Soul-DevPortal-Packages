"""FastAPI public router for @workspace/vfx-engine."""

from fastapi import APIRouter
from internal.engine import build_chromakey_spec, smooth_track_points, validate_mask_polygon
from internal.models import (
    ChromakeyConfig,
    MaskPolygon,
    MaskValidationResult,
    SmoothTrackRequest,
    StabilizationPlan,
    VFXFilterResult,
)

router = APIRouter(prefix="/api/vfx-engine", tags=["vfx-engine"])


@router.post("/chromakey", response_model=VFXFilterResult)
async def chromakey_endpoint(cfg: ChromakeyConfig) -> VFXFilterResult:
    """Generate FFmpeg chromakey/despill filter and WebGL uniforms."""
    return build_chromakey_spec(cfg)


@router.post("/validate-mask", response_model=MaskValidationResult)
async def validate_mask_endpoint(mask: MaskPolygon) -> MaskValidationResult:
    """Validate a normalized polygon mask and compute its area."""
    return validate_mask_polygon(mask)


@router.post("/smooth-track", response_model=StabilizationPlan)
async def smooth_track_endpoint(req: SmoothTrackRequest) -> StabilizationPlan:
    """Smooth 2D tracking points and compute stabilization crop margin."""
    return smooth_track_points(req.points, window=req.window)
