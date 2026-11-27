"""FastAPI public router for @workspace/ai-avatars."""

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query
from internal.engine import (
    generate_viseme_cues,
    generate_vrm_expression_track,
    get_health,
    list_avatar_models,
    plan_avatar_render,
    recommend_avatar_model,
)
from internal.models import (
    AvatarEngineTarget,
    AvatarHealthStatus,
    AvatarModelRecommendation,
    AvatarModelRecommendationRequest,
    AvatarRenderPlan,
    AvatarRenderPlanRequest,
    LipSyncModelSpec,
    VisemeCue,
    VrmExpressionTrack,
    VrmTrackRequest,
)

router = APIRouter(prefix="/api/ai-avatars", tags=["ai-avatars"])


@router.get("/health", response_model=AvatarHealthStatus)
async def health_check() -> AvatarHealthStatus:
    """Report ai-avatars service status."""
    return get_health()


@router.get("/models", response_model=List[LipSyncModelSpec])
async def get_models(target: Optional[AvatarEngineTarget] = Query(default=None)) -> List[LipSyncModelSpec]:
    """List registered lip-sync and avatar models."""
    return list_avatar_models(target=target)


@router.post("/recommend", response_model=AvatarModelRecommendation)
async def recommend_model_endpoint(req: AvatarModelRecommendationRequest) -> AvatarModelRecommendation:
    """Recommend the best-fit lip-sync model for the given VRAM, resolution, and duration constraints."""
    return recommend_avatar_model(req)


@router.post("/plan-lipsync", response_model=AvatarRenderPlan)
async def create_lipsync_plan(req: AvatarRenderPlanRequest) -> AvatarRenderPlan:
    """Generate a timed viseme, blink, and head-pose render plan."""
    try:
        return plan_avatar_render(req)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/visemes", response_model=List[VisemeCue])
async def extract_visemes(script_text: str, duration_ms: int = 3000) -> List[VisemeCue]:
    """Extract timed viseme cues for a script and duration."""
    if duration_ms <= 0:
        raise HTTPException(status_code=422, detail="duration_ms must be positive")
    return generate_viseme_cues(script_text, duration_ms)


@router.post("/vrm-tracks", response_model=VrmExpressionTrack)
async def create_vrm_tracks(req: VrmTrackRequest) -> VrmExpressionTrack:
    """Generate @pixiv/three-vrm expression keyframes from script text and emotion."""
    return generate_vrm_expression_track(req)
