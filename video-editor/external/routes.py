"""FastAPI public router for @workspace/video-editor."""

from fastapi import APIRouter, HTTPException
from internal.engine import build_ffmpeg_trim_concat, parse_timecode, validate_edl
from internal.models import (
    EDLValidationResult,
    FFmpegBuildRequest,
    FFmpegCommandSpec,
    TimecodeParseRequest,
    TimecodeParseResponse,
    TimelineEDL,
)

router = APIRouter(prefix="/api/video-editor", tags=["video-editor"])


@router.post("/parse-timecode", response_model=TimecodeParseResponse)
async def parse_timecode_endpoint(req: TimecodeParseRequest) -> TimecodeParseResponse:
    """Parse HH:MM:SS.mmm or HH:MM:SS:FF timecodes to seconds and frame count."""
    try:
        secs = parse_timecode(req.timecode, fps=req.fps)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return TimecodeParseResponse(
        timecode=req.timecode,
        seconds=secs,
        frames=int(round(secs * req.fps)),
    )


@router.post("/validate-edl", response_model=EDLValidationResult)
async def validate_edl_endpoint(edl: TimelineEDL) -> EDLValidationResult:
    """Validate an edit decision list for overlaps and track references."""
    return validate_edl(edl)


@router.post("/build-ffmpeg", response_model=FFmpegCommandSpec)
async def build_ffmpeg_endpoint(req: FFmpegBuildRequest) -> FFmpegCommandSpec:
    """Build an FFmpeg filter_complex trim/concat command from an EDL."""
    try:
        return build_ffmpeg_trim_concat(req.edl, output_path=req.output_path)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
