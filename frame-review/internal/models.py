"""Pydantic schemas for frame-review (SMPTE timecode & SQLite WAL frame_comments)."""

from typing import Literal, Optional
from pydantic import BaseModel, Field

CommentStatus = Literal["open", "resolved"]


class TimecodeToFrameRequest(BaseModel):
    timecode: str
    fps: float = Field(default=24.0, gt=0.0)
    drop_frame: bool = False


class FrameToTimecodeRequest(BaseModel):
    frame_index: int = Field(..., ge=0)
    fps: float = Field(default=24.0, gt=0.0)
    drop_frame: bool = False


class TimecodeResult(BaseModel):
    frame_index: int
    timecode: str
    fps: float
    drop_frame: bool
    seconds: float


class FrameCommentCreate(BaseModel):
    asset_id: str = Field(..., min_length=1)
    frame_index: int = Field(..., ge=0)
    fps: float = Field(default=24.0, gt=0.0)
    author: str = Field(..., min_length=1)
    body: str = Field(..., min_length=1)


class FrameCommentUpdate(BaseModel):
    body: Optional[str] = None
    status: Optional[CommentStatus] = None


class FrameComment(BaseModel):
    id: str
    asset_id: str
    frame_index: int
    timecode: str
    author: str
    body: str
    status: CommentStatus
    created_at: str
    updated_at: str
