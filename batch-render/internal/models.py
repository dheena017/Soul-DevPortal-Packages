"""Pydantic schemas for batch-render."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class RenderPreset(BaseModel):
    name: str
    width: int = Field(gt=0)
    height: int = Field(gt=0)
    fps: int = Field(default=30, gt=0)
    bitrate_kbps: int = Field(default=6000, gt=0)
    format: str = "mp4"
    codec: str = "h264"


class BatchRenderItem(BaseModel):
    id: str = Field(min_length=1)
    source_path: str = Field(min_length=1)
    duration_sec: float = Field(default=10.0, gt=0.0)
    variables: Dict[str, str] = Field(default_factory=dict)
    presets: List[str] = Field(default_factory=lambda: ["1080p-landscape"])


class BatchRenderJobRequest(BaseModel):
    job_name: str = Field(min_length=1)
    items: List[BatchRenderItem] = Field(min_length=1)
    concurrency: int = Field(default=4, ge=1, le=32)
    output_dir: str = "renders"
    composition_id: Optional[str] = None


class RenderTask(BaseModel):
    task_id: str
    item_id: str
    preset_name: str
    output_path: str
    resolved_variables: Dict[str, str]
    ffmpeg_args: List[str]
    remotion_args: List[str] = Field(default_factory=list)
    estimated_duration_sec: float
    status: Literal["pending", "running", "completed", "failed", "cancelled"] = "pending"
    error_message: Optional[str] = None


class BatchRenderPlan(BaseModel):
    job_name: str
    total_tasks: int
    deduped_count: int
    concurrency: int
    estimated_wall_clock_sec: float
    tasks: List[RenderTask]


class CsvBatchRequest(BaseModel):
    job_name: str = Field(min_length=1)
    csv_text: str = Field(min_length=1)
    default_presets: List[str] = Field(default_factory=lambda: ["1080p-landscape"])
    concurrency: int = Field(default=4, ge=1, le=32)
    output_dir: str = "renders"
    composition_id: Optional[str] = None


class BatchJobRecord(BaseModel):
    job_id: str
    job_name: str
    status: Literal["pending", "running", "completed", "failed", "cancelled"]
    total_tasks: int
    completed_tasks: int
    failed_tasks: int
    deduped_count: int
    concurrency: int
    progress_pct: float
    estimated_wall_clock_sec: float
    created_at: str
    updated_at: str
    tasks: List[RenderTask] = Field(default_factory=list)


class TaskStatusUpdateRequest(BaseModel):
    status: Literal["pending", "running", "completed", "failed", "cancelled"]
    error_message: Optional[str] = None


class BatchRenderHealthStatus(BaseModel):
    package: str = "batch-render"
    domain: str = "7. Brand, Marketing & E-Commerce"
    status: Literal["ok"] = "ok"
    storage: str = "sqlite-wal"
