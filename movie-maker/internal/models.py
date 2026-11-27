"""Pydantic schemas for movie-maker."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field, model_validator


class Resolution(BaseModel):
    width: int = Field(default=1920, ge=16, le=7680)
    height: int = Field(default=1080, ge=16, le=4320)


class SceneTransition(BaseModel):
    kind: Literal["cut", "crossfade", "dip_to_black", "wipe_left"] = "cut"
    duration_sec: float = Field(default=0.0, ge=0.0, le=10.0)


class SceneLayer(BaseModel):
    id: str = Field(..., min_length=1)
    kind: Literal["video", "image", "text", "audio", "shape"]
    source: str = Field(..., min_length=1)
    start_sec: float = Field(default=0.0, ge=0.0)
    end_sec: Optional[float] = Field(default=None, gt=0.0)
    z_index: int = 0
    opacity: float = Field(default=1.0, ge=0.0, le=1.0)

    @model_validator(mode="after")
    def _check_times(self) -> "SceneLayer":
        if self.end_sec is not None and self.end_sec <= self.start_sec:
            raise ValueError(f"Layer '{self.id}' end_sec ({self.end_sec}) must be > start_sec ({self.start_sec})")
        return self


class SceneSpec(BaseModel):
    id: str = Field(..., min_length=1)
    title: str = ""
    duration_sec: float = Field(..., gt=0.0, le=3600.0)
    layers: List[SceneLayer] = Field(default_factory=list)
    transition_out: SceneTransition = Field(default_factory=SceneTransition)


class Storyboard(BaseModel):
    title: str = Field(..., min_length=1)
    fps: int = Field(default=30, ge=1, le=240)
    resolution: Resolution = Field(default_factory=Resolution)
    scenes: List[SceneSpec] = Field(..., min_length=1)


class SceneOffset(BaseModel):
    scene_id: str
    start_sec: float
    end_sec: float
    start_frame: int
    end_frame: int


class StoryboardValidation(BaseModel):
    valid: bool
    errors: List[str] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)
    scene_count: int


class RenderPlan(BaseModel):
    title: str
    fps: int
    resolution: Resolution
    total_duration_sec: float
    total_frames: int
    scene_offsets: List[SceneOffset]
    ffmpeg_filter_script: str
    warnings: List[str] = Field(default_factory=list)
