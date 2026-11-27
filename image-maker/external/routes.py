"""FastAPI public router for @workspace/image-maker."""

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from internal.engine import build_comfyui_workflow, render_canvas_svg
from internal.models import CanvasComposition, ComfyWorkflowSpec, GenerationPrompt

router = APIRouter(prefix="/api/image-maker", tags=["image-maker"])


@router.post("/comfy-workflow", response_model=ComfyWorkflowSpec)
async def comfy_workflow_endpoint(prompt: GenerationPrompt) -> ComfyWorkflowSpec:
    """Generate a ComfyUI API node graph for FLUX.1 or SDXL."""
    try:
        return build_comfyui_workflow(prompt)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/compose-svg")
async def compose_svg_endpoint(comp: CanvasComposition) -> Response:
    """Render a layered CanvasComposition into an SVG document."""
    svg = render_canvas_svg(comp)
    return Response(content=svg, media_type="image/svg+xml")
