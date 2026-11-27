"""FastAPI public router for @workspace/ai-dubbing."""

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query
from internal.engine import (
    build_atempo_chain,
    build_ffmpeg_mix_plan,
    export_srt,
    list_dubbing_models,
    parse_subtitles,
    plan_dubbing,
)
from internal.models import (
    DubbingModelSpec,
    DubbingPlanRequest,
    DubbingPlanResult,
    DubbingStage,
    FfmpegMixPlan,
    FfmpegMixRequest,
    SubtitleExportRequest,
    SubtitleParseRequest,
    TranscriptSegment,
)

router = APIRouter(prefix="/api/ai-dubbing", tags=["ai-dubbing"])


@router.get("/models", response_model=List[DubbingModelSpec])
async def get_models(stage: Optional[DubbingStage] = Query(default=None)) -> List[DubbingModelSpec]:
    """List registered ASR, TTS, and translation models."""
    return list_dubbing_models(stage=stage)


@router.post("/plan", response_model=DubbingPlanResult)
async def create_dubbing_plan(req: DubbingPlanRequest) -> DubbingPlanResult:
    """Plan dubbing segment timing and FFmpeg atempo chains."""
    try:
        return plan_dubbing(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/atempo-chain")
async def get_atempo_chain(speed_ratio: float = Query(gt=0.0)) -> dict:
    """Build a valid FFmpeg atempo filter chain for any positive speed ratio."""
    return {"speed_ratio": speed_ratio, "filter": build_atempo_chain(speed_ratio)}


@router.post("/subtitles/parse", response_model=List[TranscriptSegment])
async def parse_subtitle_content(req: SubtitleParseRequest) -> List[TranscriptSegment]:
    """Parse SRT or WebVTT subtitle content into TranscriptSegment items."""
    try:
        return parse_subtitles(req.content, fmt=req.format, default_speaker_id=req.default_speaker_id)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/subtitles/export-srt")
async def export_subtitle_srt(req: SubtitleExportRequest) -> dict:
    """Export TranscriptSegment items into SRT format."""
    return {"srt": export_srt(req.segments, include_speaker_prefix=req.include_speaker_prefix)}


@router.post("/ffmpeg-mix", response_model=FfmpegMixPlan)
async def create_ffmpeg_mix_plan(req: FfmpegMixRequest) -> FfmpegMixPlan:
    """Generate an FFmpeg filter_complex and CLI command to mix dubbed segments."""
    try:
        return build_ffmpeg_mix_plan(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
