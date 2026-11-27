"""FastAPI public router for @workspace/podcast-studio."""

from typing import Dict, List
from fastapi import APIRouter
from pydantic import BaseModel

from internal.engine import build_loudnorm_two_pass, export_chapters, list_loudness_presets
from internal.models import (
    ChapterExportResult,
    ChapterFormat,
    ChapterMarker,
    LoudnormTwoPassPlan,
    MasteringRequest,
)

router = APIRouter(prefix="/api/podcast-studio", tags=["podcast-studio"])


class ChapterExportBody(BaseModel):
    chapters: List[ChapterMarker]
    format: ChapterFormat = ChapterFormat.FFMETADATA


@router.get("/targets", response_model=Dict[str, Dict[str, float]])
async def get_targets() -> Dict[str, Dict[str, float]]:
    """List standard podcast & broadcast LUFS/true-peak presets."""
    return list_loudness_presets()


@router.post("/mastering/loudnorm-plan", response_model=LoudnormTwoPassPlan)
async def create_loudnorm_plan(req: MasteringRequest) -> LoudnormTwoPassPlan:
    """Generate two-pass FFmpeg loudnorm commands."""
    return build_loudnorm_two_pass(req)


@router.post("/chapters/export", response_model=ChapterExportResult)
async def export_chapter_markers(body: ChapterExportBody) -> ChapterExportResult:
    """Export chapter markers to FFMETADATA1, Podlove JSON, or WebVTT."""
    return export_chapters(body.chapters, body.format)
