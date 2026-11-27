"""FastAPI public router for @workspace/text-video-edit."""

from typing import List
from fastapi import APIRouter
from internal.engine import build_ffmpeg_select_expr, diff_transcript_to_edl
from internal.models import TextVideoEditPlan, TimeRange, TranscriptEditRequest

router = APIRouter(prefix="/api/text-video-edit", tags=["text-video-edit"])


@router.post("/diff-edl", response_model=TextVideoEditPlan)
async def compute_diff_edl(req: TranscriptEditRequest) -> TextVideoEditPlan:
    """Compute word-level transcript diff, kept/cut time ranges, and FFmpeg filters."""
    return diff_transcript_to_edl(req)


@router.post("/ffmpeg-filter")
async def generate_ffmpeg_filter(kept_ranges: List[TimeRange]) -> dict:
    """Generate FFmpeg select/aselect/filter_complex strings from kept time ranges."""
    v_filter, a_filter, filter_complex = build_ffmpeg_select_expr(kept_ranges)
    return {
        "ffmpeg_select_filter": v_filter,
        "ffmpeg_aselect_filter": a_filter,
        "ffmpeg_filter_complex": filter_complex,
    }
