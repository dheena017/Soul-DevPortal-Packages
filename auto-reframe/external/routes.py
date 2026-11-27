"""FastAPI public router for @workspace/auto-reframe."""

from fastapi import APIRouter, Query
from internal.engine import compute_crop_dimensions, compute_reframe_plan
from internal.models import ReframePlan, ReframeRequest, TargetAspectRatio

router = APIRouter(prefix="/api/auto-reframe", tags=["auto-reframe"])


@router.get("/crop-box")
async def get_crop_box(
    source_width: int = Query(gt=0),
    source_height: int = Query(gt=0),
    target_aspect: TargetAspectRatio = Query(default=TargetAspectRatio.VERTICAL_9_16),
) -> dict:
    """Compute target even-dimension crop width and height for a given aspect ratio."""
    w, h = compute_crop_dimensions(source_width, source_height, target_aspect)
    return {"crop_w": w, "crop_h": h, "target_aspect": target_aspect.value}


@router.post("/plan", response_model=ReframePlan)
async def create_reframe_plan(req: ReframeRequest) -> ReframePlan:
    """Compute subject-tracked crop keyframes and FFmpeg crop filter."""
    return compute_reframe_plan(req)
