"""FastAPI public router for @workspace/stem-splitter."""

from typing import Dict, List
from fastapi import APIRouter

from internal.engine import compile_stem_mixdown, list_model_capabilities, plan_separation
from internal.models import MixdownPlan, SeparationPlan, SeparationRequest, StemMixChannel

router = APIRouter(prefix="/api/stem-splitter", tags=["stem-splitter"])


@router.get("/models", response_model=Dict[str, List[str]])
async def get_models() -> Dict[str, List[str]]:
    """List supported stem separation models and their available stems."""
    return list_model_capabilities()


@router.post("/separate/plan", response_model=SeparationPlan)
async def create_separation_plan(req: SeparationRequest) -> SeparationPlan:
    """Plan a Demucs/UVR stem separation job."""
    return plan_separation(req)


@router.post("/mixdown/compile", response_model=MixdownPlan)
async def create_mixdown_plan(channels: List[StemMixChannel]) -> MixdownPlan:
    """Compile mute/solo stem channels into an FFmpeg amix filter_complex string."""
    return compile_stem_mixdown(channels)
