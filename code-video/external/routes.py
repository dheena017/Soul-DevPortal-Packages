"""FastAPI public router for @workspace/code-video."""

from fastapi import APIRouter, HTTPException
from internal.engine import build_code_timeline, compute_code_diff
from internal.models import (
    CodeDiffRequest,
    CodeDiffResult,
    CodeTimeline,
    CodeTimelineRequest,
)

router = APIRouter(prefix="/api/code-video", tags=["code-video"])


@router.post("/diff", response_model=CodeDiffResult)
async def diff_endpoint(req: CodeDiffRequest) -> CodeDiffResult:
    """Compute a line-level syntax diff between two code versions."""
    return compute_code_diff(req.before_code, req.after_code, req.language)


@router.post("/timeline", response_model=CodeTimeline)
async def timeline_endpoint(req: CodeTimelineRequest) -> CodeTimeline:
    """Build a typing animation and highlight timeline across code slides."""
    try:
        return build_code_timeline(req.slides, req.chars_per_sec)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
