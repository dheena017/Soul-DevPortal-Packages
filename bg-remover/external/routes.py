"""FastAPI public router for @workspace/bg-remover."""

from fastapi import APIRouter, HTTPException
from internal.engine import analyze_alpha_mask, plan_background_removal
from internal.models import (
    AnalyzeMaskRequest,
    MaskMetrics,
    MattingPlan,
    PlanMattingRequest,
)

router = APIRouter(prefix="/api/bg-remover", tags=["bg-remover"])


@router.post("/plan-matting", response_model=MattingPlan)
async def plan_matting_endpoint(req: PlanMattingRequest) -> MattingPlan:
    """Validate matting thresholds and estimate WASM/local segmentation plan."""
    return plan_background_removal(req.config, width=req.width, height=req.height)


@router.post("/analyze-mask", response_model=MaskMetrics)
async def analyze_mask_endpoint(req: AnalyzeMaskRequest) -> MaskMetrics:
    """Compute foreground ratio and tight bounding box from a 2D alpha mask."""
    try:
        return analyze_alpha_mask(req.mask_rows, threshold=req.threshold)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
