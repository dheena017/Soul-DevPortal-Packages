"""FastAPI public router for @workspace/render-3d."""

from typing import Dict
from fastapi import APIRouter, HTTPException

from internal.engine import build_render_job, list_render_presets
from internal.models import RenderJobSpec, RenderPresetRequest

router = APIRouter(prefix="/api/render-3d", tags=["render-3d"])


@router.get("/presets", response_model=Dict[str, Dict[str, object]])
async def get_presets() -> Dict[str, Dict[str, object]]:
    """List Cycles and EEVEE Next render presets."""
    return list_render_presets()


@router.post("/render/plan", response_model=RenderJobSpec)
async def create_render_plan(req: RenderPresetRequest) -> RenderJobSpec:
    """Build headless Blender CLI command and bpy overrides for a render job."""
    try:
        return build_render_job(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
