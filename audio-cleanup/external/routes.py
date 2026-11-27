"""FastAPI public router for @workspace/audio-cleanup."""

from typing import Dict, List
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from internal.engine import (
    analyze_pcm_samples,
    build_cleanup_pipeline,
    estimate_noise_floor,
    get_default_job_store,
    get_health,
    list_cleanup_profiles,
    process_pcm_samples,
    recommend_cleanup_config,
)
from internal.models import (
    AudioCleanupHealthStatus,
    AudioMetrics,
    CleanupConfig,
    CleanupJobRecord,
    CleanupPipelinePlan,
    CleanupRecommendation,
    NoiseFloorEstimate,
    PcmProcessRequest,
    PcmProcessResult,
)

router = APIRouter(prefix="/api/audio-cleanup", tags=["audio-cleanup"])


class AnalyzeNoiseBody(BaseModel):
    rms_db_frames: List[float]
    low_latency: bool = False
    sample_rate_hz: int = 48000


class AnalyzePcmBody(BaseModel):
    samples: List[float]
    sample_rate_hz: int = 48000


@router.get("/health", response_model=AudioCleanupHealthStatus)
async def health_check() -> AudioCleanupHealthStatus:
    """Report audio-cleanup service status."""
    return get_health()


@router.get("/profiles", response_model=Dict[str, CleanupConfig])
async def get_profiles() -> Dict[str, CleanupConfig]:
    """List built-in vocal cleanup profiles."""
    return list_cleanup_profiles()


@router.post("/analyze-noise", response_model=NoiseFloorEstimate)
async def analyze_noise(body: AnalyzeNoiseBody) -> NoiseFloorEstimate:
    """Estimate noise floor, SNR, and recommended cleanup profile from RMS dBFS frames."""
    try:
        return estimate_noise_floor(body.rms_db_frames)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/recommend", response_model=CleanupRecommendation)
async def recommend_cleanup(body: AnalyzeNoiseBody) -> CleanupRecommendation:
    """Analyze RMS frames and return a tuned CleanupConfig and pipeline plan."""
    try:
        return recommend_cleanup_config(
            body.rms_db_frames,
            low_latency=body.low_latency,
            sample_rate_hz=body.sample_rate_hz,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/pipeline/plan", response_model=CleanupPipelinePlan)
async def plan_pipeline(config: CleanupConfig) -> CleanupPipelinePlan:
    """Build an ordered RNNoise + DeepFilterNet cleanup pipeline."""
    return build_cleanup_pipeline(config)


@router.post("/analyze-pcm", response_model=AudioMetrics)
async def analyze_pcm(body: AnalyzePcmBody) -> AudioMetrics:
    """Compute RMS, peak, DC offset, clipping, and noise floor metrics for mono float PCM."""
    try:
        return analyze_pcm_samples(body.samples, body.sample_rate_hz)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/process", response_model=PcmProcessResult)
async def process_pcm(req: PcmProcessRequest) -> PcmProcessResult:
    """Clean mono float PCM samples and log the run in SQLite WAL."""
    try:
        result = process_pcm_samples(req)
        get_default_job_store().record_job(result)
        return result
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("/jobs", response_model=List[CleanupJobRecord])
async def list_jobs(limit: int = Query(50, ge=1, le=500)) -> List[CleanupJobRecord]:
    """List recent audio cleanup runs recorded in SQLite WAL."""
    return get_default_job_store().list_jobs(limit=limit)
