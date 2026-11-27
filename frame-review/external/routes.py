"""FastAPI public router for @workspace/frame-review."""

from typing import List, Optional
from fastapi import APIRouter, HTTPException
from internal.engine import FrameCommentStore, frame_to_timecode, timecode_to_frame
from internal.models import (
    CommentStatus,
    FrameComment,
    FrameCommentCreate,
    FrameCommentUpdate,
    FrameToTimecodeRequest,
    TimecodeResult,
    TimecodeToFrameRequest,
)

router = APIRouter(prefix="/api/frame-review", tags=["frame-review"])
_default_store = FrameCommentStore()


@router.post("/timecode/to-frame", response_model=TimecodeResult)
async def tc_to_frame_endpoint(req: TimecodeToFrameRequest) -> TimecodeResult:
    """Convert SMPTE timecode to a 0-based frame index."""
    try:
        return timecode_to_frame(req.timecode, req.fps, req.drop_frame)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/timecode/from-frame", response_model=TimecodeResult)
async def frame_to_tc_endpoint(req: FrameToTimecodeRequest) -> TimecodeResult:
    """Convert a 0-based frame index to SMPTE timecode."""
    try:
        return frame_to_timecode(req.frame_index, req.fps, req.drop_frame)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/comments", response_model=FrameComment, status_code=201)
async def create_comment_endpoint(req: FrameCommentCreate) -> FrameComment:
    """Create a frame-accurate review comment."""
    return _default_store.create_comment(req)


@router.get("/comments/{asset_id}", response_model=List[FrameComment])
async def list_comments_endpoint(
    asset_id: str,
    status: Optional[CommentStatus] = None,
) -> List[FrameComment]:
    """List review comments for an asset."""
    return _default_store.list_comments(asset_id, status=status)


@router.patch("/comments/{comment_id}", response_model=FrameComment)
async def update_comment_endpoint(comment_id: str, req: FrameCommentUpdate) -> FrameComment:
    """Update or resolve a review comment."""
    updated = _default_store.update_comment(comment_id, req)
    if updated is None:
        raise HTTPException(status_code=404, detail="Comment not found")
    return updated


@router.delete("/comments/{comment_id}")
async def delete_comment_endpoint(comment_id: str) -> dict:
    """Delete a review comment by ID."""
    if not _default_store.delete_comment(comment_id):
        raise HTTPException(status_code=404, detail="Comment not found")
    return {"deleted": True, "id": comment_id}
