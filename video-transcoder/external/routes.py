"""FastAPI public router for @workspace/video-transcoder."""

from typing import List
from fastapi import APIRouter, HTTPException, Query
from internal.engine import build_transcode_command, generate_hls_abr_ladder
from internal.models import ABRLadderRung, TranscodeCommandSpec, TranscodeProfile

router = APIRouter(prefix="/api/video-transcoder", tags=["video-transcoder"])


@router.get("/abr-ladder", response_model=List[ABRLadderRung])
async def get_abr_ladder(source_height: int = Query(default=1080, ge=144, le=4320)) -> List[ABRLadderRung]:
    """Return an HLS adaptive bitrate ladder capped at source_height."""
    return generate_hls_abr_ladder(source_height)


@router.post("/build-command", response_model=TranscodeCommandSpec)
async def build_transcode_endpoint(profile: TranscodeProfile) -> TranscodeCommandSpec:
    """Build an FFmpeg hardware-accelerated or CPU transcode command."""
    try:
        return build_transcode_command(profile)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
