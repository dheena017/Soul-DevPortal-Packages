"""FastAPI public router for @workspace/image-upscaler."""

from typing import Dict
from fastapi import APIRouter
from internal.engine import UPSCALE_MODELS, plan_tiled_upscale
from internal.models import TileGridPlan, UpscaleModel, UpscaleModelInfo, UpscaleRequest

router = APIRouter(prefix="/api/image-upscaler", tags=["image-upscaler"])


@router.get("/models", response_model=Dict[UpscaleModel, UpscaleModelInfo])
async def list_upscale_models() -> Dict[UpscaleModel, UpscaleModelInfo]:
    """List supported super-resolution models and their VRAM baselines."""
    return UPSCALE_MODELS


@router.post("/plan-upscale", response_model=TileGridPlan)
async def plan_upscale_endpoint(req: UpscaleRequest) -> TileGridPlan:
    """Compute a tiled super-resolution execution plan."""
    return plan_tiled_upscale(req)
