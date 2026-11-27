"""FastAPI public router for @workspace/movie-maker."""

from typing import Dict
from fastapi import APIRouter, HTTPException
from internal.engine import RESOLUTION_PRESETS, compile_render_plan, validate_storyboard
from internal.models import RenderPlan, Resolution, Storyboard, StoryboardValidation

router = APIRouter(prefix="/api/movie-maker", tags=["movie-maker"])


@router.get("/presets", response_model=Dict[str, Resolution])
async def get_resolution_presets() -> Dict[str, Resolution]:
    """Return standard video resolution presets."""
    return RESOLUTION_PRESETS


@router.post("/validate", response_model=StoryboardValidation)
async def validate_storyboard_endpoint(board: Storyboard) -> StoryboardValidation:
    """Validate a storyboard's scenes, layers, and transitions."""
    return validate_storyboard(board)


@router.post("/compile-plan", response_model=RenderPlan)
async def compile_plan_endpoint(board: Storyboard) -> RenderPlan:
    """Compile a validated storyboard into a frame-accurate render plan."""
    try:
        return compile_render_plan(board)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
