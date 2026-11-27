"""FastAPI public router for @workspace/motion-2d."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import interpolate_property, sample_timeline, validate_lottie_payload
from internal.models import (
    EvaluateRequest,
    EvaluateResponse,
    LottieSummary,
    LottieValidationRequest,
    SampleLayerRequest,
    SampledFrame,
)

router = APIRouter(prefix="/api/motion-2d", tags=["motion-2d"])


@router.post("/evaluate", response_model=EvaluateResponse)
async def evaluate_property_endpoint(req: EvaluateRequest) -> EvaluateResponse:
    """Evaluate an animated property at a specific timestamp."""
    try:
        val = interpolate_property(req.property, req.time_sec)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return EvaluateResponse(name=req.property.name, time_sec=req.time_sec, value=val)


@router.post("/sample-layer", response_model=List[SampledFrame])
async def sample_layer_endpoint(req: SampleLayerRequest) -> List[SampledFrame]:
    """Sample all properties of a motion layer at the requested frame rate."""
    try:
        return sample_timeline(req.layer, fps=req.fps)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/validate-lottie", response_model=LottieSummary)
async def validate_lottie_endpoint(req: LottieValidationRequest) -> LottieSummary:
    """Validate a Lottie JSON payload and summarize its composition."""
    return validate_lottie_payload(req.payload)
