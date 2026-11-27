"""Pydantic schemas for gif-clipper."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field


DitherMode = Literal["bayer", "floyd_steinberg", "sierra2_4a", "none"]


class GifExportConfig(BaseModel):
    input_path: str = Field(..., min_length=1)
    output_path: str = Field(default="clip.gif", min_length=1)
    start_sec: float = Field(default=0.0, ge=0.0)
    duration_sec: float = Field(default=5.0, gt=0.1, le=60.0)
    width: int = Field(default=480, ge=32, le=1920)
    fps: int = Field(default=15, ge=1, le=50)
    max_colors: int = Field(default=128, ge=2, le=256)
    dither: DitherMode = "bayer"
    bayer_scale: int = Field(default=3, ge=0, le=5)
    loop_count: int = Field(default=0, ge=0, le=100)


class GifPreset(BaseModel):
    name: str
    width: int
    fps: int
    max_colors: int
    dither: DitherMode


class GifCommandSpec(BaseModel):
    filter_complex: str
    args: List[str]
    command_str: str
    estimated_frames: int
    warnings: List[str] = Field(default_factory=list)
