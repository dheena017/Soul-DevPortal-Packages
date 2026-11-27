"""Pydantic schemas for video-editor."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field, model_validator


class TimecodeParseRequest(BaseModel):
    timecode: str = Field(..., min_length=1)
    fps: float = Field(default=30.0, gt=0.0, le=240.0)


class TimecodeParseResponse(BaseModel):
    timecode: str
    seconds: float
    frames: int


class TrackSpec(BaseModel):
    id: str = Field(..., min_length=1)
    kind: Literal["video", "audio"]
    muted: bool = False
    locked: bool = False


class ClipItem(BaseModel):
    id: str = Field(..., min_length=1)
    source: str = Field(..., min_length=1)
    track_id: str = Field(..., min_length=1)
    in_sec: float = Field(..., ge=0.0)
    out_sec: float = Field(..., gt=0.0)
    timeline_start_sec: float = Field(..., ge=0.0)
    speed: float = Field(default=1.0, gt=0.0, le=16.0)
    volume: float = Field(default=1.0, ge=0.0, le=4.0)

    @model_validator(mode="after")
    def _check_in_out(self) -> "ClipItem":
        if self.out_sec <= self.in_sec:
            raise ValueError(f"Clip '{self.id}' out_sec ({self.out_sec}) must be > in_sec ({self.in_sec})")
        return self

    @property
    def timeline_duration_sec(self) -> float:
        return (self.out_sec - self.in_sec) / self.speed


class TimelineEDL(BaseModel):
    fps: float = Field(default=30.0, gt=0.0, le=240.0)
    tracks: List[TrackSpec] = Field(..., min_length=1)
    clips: List[ClipItem] = Field(default_factory=list)


class EDLValidationResult(BaseModel):
    valid: bool
    errors: List[str] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)
    total_duration_sec: float


class FFmpegBuildRequest(BaseModel):
    edl: TimelineEDL
    output_path: str = Field(default="output.mp4", min_length=1)


class FFmpegCommandSpec(BaseModel):
    inputs: List[str]
    filter_complex: str
    args: List[str]
    command_str: str
