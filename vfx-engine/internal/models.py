"""Pydantic schemas for vfx-engine."""

from typing import Dict, List, Tuple
from pydantic import BaseModel, Field


class RGBColor(BaseModel):
    r: int = Field(default=0, ge=0, le=255)
    g: int = Field(default=255, ge=0, le=255)
    b: int = Field(default=0, ge=0, le=255)


class ChromakeyConfig(BaseModel):
    key_color: RGBColor = Field(default_factory=RGBColor)
    similarity: float = Field(default=0.15, ge=0.01, le=1.0)
    smoothness: float = Field(default=0.08, ge=0.0, le=1.0)
    spill_reduction: float = Field(default=0.35, ge=0.0, le=1.0)


class VFXFilterResult(BaseModel):
    hex_color: str
    yuv_chroma: Tuple[float, float, float]
    ffmpeg_filter: str
    glsl_uniforms: Dict[str, object]


class MaskPolygon(BaseModel):
    points: List[Tuple[float, float]] = Field(..., min_length=3)
    feather_px: float = Field(default=2.0, ge=0.0, le=200.0)
    inverted: bool = False


class MaskValidationResult(BaseModel):
    valid: bool
    area_normalized: float
    errors: List[str] = Field(default_factory=list)


class TrackPoint(BaseModel):
    frame: int = Field(..., ge=0)
    x: float
    y: float
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)


class SmoothTrackRequest(BaseModel):
    points: List[TrackPoint] = Field(..., min_length=1)
    window: int = Field(default=5, ge=1, le=61)


class StabilizationPlan(BaseModel):
    point_count: int
    raw_jitter: float
    smoothed_jitter: float
    recommended_crop_pct: float
    smoothed_points: List[TrackPoint]
