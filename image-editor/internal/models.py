"""Pydantic schemas for image-editor."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field


class CropRect(BaseModel):
    x: int = Field(..., ge=0)
    y: int = Field(..., ge=0)
    width: int = Field(..., gt=0)
    height: int = Field(..., gt=0)


class ResizeSpec(BaseModel):
    width: int = Field(..., gt=0, le=16384)
    height: int = Field(..., gt=0, le=16384)
    mode: Literal["fit", "fill", "exact"] = "fit"


class RotateFlipSpec(BaseModel):
    angle_deg: Literal[0, 90, 180, 270] = 0
    flip_h: bool = False
    flip_v: bool = False


class FilterAdjustments(BaseModel):
    brightness: float = Field(default=1.0, ge=0.0, le=3.0)
    contrast: float = Field(default=1.0, ge=0.0, le=3.0)
    saturation: float = Field(default=1.0, ge=0.0, le=3.0)
    blur_sigma: float = Field(default=0.0, ge=0.0, le=50.0)


class TransformPipeline(BaseModel):
    source_width: int = Field(..., gt=0)
    source_height: int = Field(..., gt=0)
    crop: Optional[CropRect] = None
    resize: Optional[ResizeSpec] = None
    rotate_flip: RotateFlipSpec = Field(default_factory=RotateFlipSpec)
    filters: FilterAdjustments = Field(default_factory=FilterAdjustments)


class TransformPlan(BaseModel):
    valid: bool
    output_width: int
    output_height: int
    vips_ops: List[str]
    ffmpeg_vf: str
    errors: List[str] = Field(default_factory=list)
