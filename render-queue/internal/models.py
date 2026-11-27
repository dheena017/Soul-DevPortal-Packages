"""Pydantic schemas for render-queue (SQLite WAL priority job queue state machine)."""

from typing import Any, Dict, Literal, Optional
from pydantic import BaseModel, Field

JobStatus = Literal["queued", "running", "completed", "failed", "cancelled"]


class RenderJobCreate(BaseModel):
    project_id: str = Field(..., min_length=1)
    preset: str = Field(default="1080p_h264")
    priority: int = Field(default=5, ge=1, le=10)
    max_retries: int = Field(default=2, ge=0, le=10)
    payload: Dict[str, Any] = Field(default_factory=dict)


class RenderJob(BaseModel):
    job_id: str
    project_id: str
    preset: str
    priority: int
    status: JobStatus
    attempts: int
    max_retries: int
    payload: Dict[str, Any]
    output_uri: Optional[str] = None
    last_error: Optional[str] = None
    created_at: str
    updated_at: str


class JobCompleteRequest(BaseModel):
    output_uri: Optional[str] = None


class JobFailRequest(BaseModel):
    error: str = Field(..., min_length=1)
