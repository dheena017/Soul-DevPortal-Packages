"""FastAPI public router for @workspace/subtitles."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import (
    check_readability,
    group_karaoke_words,
    parse_srt,
    parse_vtt,
    serialize_srt,
    serialize_vtt,
)
from internal.models import (
    ConvertSubtitleRequest,
    ConvertSubtitleResponse,
    KaraokeGroupRequest,
    ReadabilityReport,
    SubtitleCue,
)

router = APIRouter(prefix="/api/subtitles", tags=["subtitles"])


@router.post("/convert", response_model=ConvertSubtitleResponse)
async def convert_subtitles_endpoint(req: ConvertSubtitleRequest) -> ConvertSubtitleResponse:
    """Parse SRT/WebVTT subtitles and serialize to the target format."""
    try:
        cues = parse_srt(req.content) if req.source_format == "srt" else parse_vtt(req.content)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    output = serialize_srt(cues) if req.target_format == "srt" else serialize_vtt(cues)
    return ConvertSubtitleResponse(cue_count=len(cues), cues=cues, output=output)


@router.post("/check-readability", response_model=ReadabilityReport)
async def check_readability_endpoint(cues: List[SubtitleCue]) -> ReadabilityReport:
    """Evaluate CPS reading speed and cue durations."""
    return check_readability(cues)


@router.post("/group-words", response_model=List[SubtitleCue])
async def group_words_endpoint(req: KaraokeGroupRequest) -> List[SubtitleCue]:
    """Group word-level timestamps into subtitle cues."""
    return group_karaoke_words(req.words, max_chars=req.max_chars, max_duration_sec=req.max_duration_sec)
