"""FastAPI public router for @workspace/ai-video."""

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query
from internal.engine import (
    get_health,
    get_model,
    list_models,
    recommend_video_model,
    snap_resolution,
    validate_generation_request,
)
from internal.models import (
    DeploymentTarget,
    SnapResolutionRequest,
    SnapResolutionResult,
    VideoGenRequest,
    VideoHealthStatus,
    VideoModelRecommendation,
    VideoModelRecommendationRequest,
    VideoModelSpec,
    VideoValidationResult,
)

router = APIRouter(prefix="/api/ai-video", tags=["ai-video"])


@router.get("/health", response_model=VideoHealthStatus)
async def health_check() -> VideoHealthStatus:
    """Report ai-video service status."""
    return get_health()


@router.get("/models", response_model=List[VideoModelSpec])
async def get_models(target: Optional[DeploymentTarget] = Query(default=None)) -> List[VideoModelSpec]:
    """List registered local and cloud video generation models."""
    return list_models(target=target)


@router.get("/models/{model_id}", response_model=VideoModelSpec)
async def get_model_by_id(model_id: str) -> VideoModelSpec:
    """Get specifications for a specific video generation model."""
    try:
        return get_model(model_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/recommend", response_model=VideoModelRecommendation)
async def recommend_model_endpoint(req: VideoModelRecommendationRequest) -> VideoModelRecommendation:
    """Recommend the best local or cloud video model for VRAM, cost, and resolution."""
    return recommend_video_model(req)


@router.post("/snap-resolution", response_model=SnapResolutionResult)
async def snap_resolution_endpoint(req: SnapResolutionRequest) -> SnapResolutionResult:
    """Snap target width/height to valid model bounds and dimension_step."""
    try:
        return snap_resolution(req)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/validate", response_model=VideoValidationResult)
async def validate_request(req: VideoGenRequest) -> VideoValidationResult:
    """Validate generation parameters, VRAM, and cost for a video request."""
    try:
        return validate_generation_request(req)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
