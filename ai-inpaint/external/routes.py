"""FastAPI public router for @workspace/ai-inpaint."""

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query
from internal.engine import (
    get_health,
    list_inpaint_models,
    plan_inpaint_job,
    recommend_inpaint_model,
    render_mask_svg,
    stroke_to_mask_region,
)
from internal.models import (
    InpaintHealthStatus,
    InpaintJobPlan,
    InpaintJobRequest,
    InpaintModelRecommendation,
    InpaintModelRecommendationRequest,
    InpaintModelSpec,
    InpaintTarget,
    KonvaStrokeRequest,
    MaskRegion,
    MaskSvgRequest,
    MaskSvgResult,
)

router = APIRouter(prefix="/api/ai-inpaint", tags=["ai-inpaint"])


@router.get("/health", response_model=InpaintHealthStatus)
async def health_check() -> InpaintHealthStatus:
    """Report ai-inpaint service status."""
    return get_health()


@router.get("/models", response_model=List[InpaintModelSpec])
async def get_models(target: Optional[InpaintTarget] = Query(default=None)) -> List[InpaintModelSpec]:
    """List registered segmentation and video inpainting models."""
    return list_inpaint_models(target=target)


@router.post("/recommend", response_model=InpaintModelRecommendation)
async def recommend_model_endpoint(req: InpaintModelRecommendationRequest) -> InpaintModelRecommendation:
    """Recommend the best segmentation or video inpainting model for VRAM and resolution."""
    return recommend_inpaint_model(req)


@router.post("/plan", response_model=InpaintJobPlan)
async def create_inpaint_plan(req: InpaintJobRequest) -> InpaintJobPlan:
    """Validate mask geometry and compute temporal chunking plan."""
    try:
        return plan_inpaint_job(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/stroke-to-mask", response_model=MaskRegion)
async def stroke_to_mask_endpoint(req: KonvaStrokeRequest) -> MaskRegion:
    """Convert a react-konva flat brush stroke into a MaskRegion."""
    try:
        return stroke_to_mask_region(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/mask-svg", response_model=MaskSvgResult)
async def mask_svg_endpoint(req: MaskSvgRequest) -> MaskSvgResult:
    """Render MaskRegion list into a black/white alpha-mask SVG."""
    return render_mask_svg(req)
