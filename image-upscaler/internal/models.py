"""Pydantic schemas for image-upscaler."""

from typing import List, Literal
from pydantic import BaseModel, Field

UpscaleModel = Literal["realesrgan-x4plus", "realesrgan-x4plus-anime", "swinir-4x", "lanczos"]


class UpscaleRequest(BaseModel):
    source_width: int = Field(..., gt=0, le=8192)
    source_height: int = Field(..., gt=0, le=8192)
    scale: Literal[2, 4] = 4
    model: UpscaleModel = "realesrgan-x4plus"
    tile_size: int = Field(default=512, ge=128, le=1024)
    tile_pad: int = Field(default=16, ge=0, le=64)
    face_restore: bool = False
    denoise_strength: float = Field(default=0.25, ge=0.0, le=1.0)


class UpscaleModelInfo(BaseModel):
    id: UpscaleModel
    native_scale: int
    domain: str
    base_vram_mb: int


class TileGridPlan(BaseModel):
    model: UpscaleModel
    scale: int
    output_width: int
    output_height: int
    tiles_x: int
    tiles_y: int
    total_tiles: int
    effective_tile_px: int
    estimated_vram_mb: int
    pipeline_steps: List[str]
    warnings: List[str] = Field(default_factory=list)
