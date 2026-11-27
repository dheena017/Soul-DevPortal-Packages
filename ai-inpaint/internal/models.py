"""Pydantic schemas for ai-inpaint."""

from enum import Enum
from typing import List, Literal, Optional
from pydantic import BaseModel, Field


class InpaintTarget(str, Enum):
    LOCAL = "local"
    CLOUD = "cloud"


class MaskShape(str, Enum):
    BBOX = "bbox"
    POLYGON = "polygon"


class InpaintModelSpec(BaseModel):
    id: str
    name: str
    target: InpaintTarget
    role: str
    supports_temporal_propagation: bool
    default_temporal_window: int = Field(ge=1)
    min_vram_gb: float = 0.0


class MaskPoint(BaseModel):
    x: int = Field(ge=0)
    y: int = Field(ge=0)


class MaskBBox(BaseModel):
    x: int = Field(ge=0)
    y: int = Field(ge=0)
    width: int = Field(gt=0)
    height: int = Field(gt=0)


class MaskRegion(BaseModel):
    id: str
    shape: MaskShape
    bbox: Optional[MaskBBox] = None
    points: List[MaskPoint] = Field(default_factory=list)
    feather_px: int = Field(default=4, ge=0, le=64)
    start_frame: int = Field(default=0, ge=0)
    end_frame: Optional[int] = Field(default=None, ge=0)


class InpaintJobRequest(BaseModel):
    model_id: str = "propainter"
    frame_width: int = Field(gt=0)
    frame_height: int = Field(gt=0)
    total_frames: int = Field(gt=0)
    fps: int = Field(default=24, gt=0)
    regions: List[MaskRegion] = Field(min_length=1)
    temporal_window: Optional[int] = Field(default=None, ge=8, le=120)
    temporal_overlap: int = Field(default=8, ge=0, le=32)


class FrameChunk(BaseModel):
    chunk_index: int
    start_frame: int
    end_frame: int


class InpaintJobPlan(BaseModel):
    valid: bool
    model_id: str
    total_masked_area_px: float
    mask_coverage_pct: float
    chunk_ranges: List[FrameChunk]
    estimated_vram_gb: float
    ffmpeg_delogo_fallback: Optional[str] = None
    warnings: List[str] = Field(default_factory=list)


class KonvaStrokeRequest(BaseModel):
    region_id: str = "brush-1"
    flat_points: List[float] = Field(min_length=4)
    stroke_width: int = Field(default=16, ge=1, le=256)
    frame_width: int = Field(gt=0)
    frame_height: int = Field(gt=0)
    as_bbox: bool = False


class MaskSvgRequest(BaseModel):
    frame_width: int = Field(gt=0)
    frame_height: int = Field(gt=0)
    regions: List[MaskRegion] = Field(min_length=1)


class MaskSvgResult(BaseModel):
    svg: str
    width: int
    height: int
    region_count: int


class InpaintModelRecommendationRequest(BaseModel):
    available_vram_gb: float = Field(default=8.0, ge=0.0)
    role: str = "video-inpainting"
    prefer_target: Optional[InpaintTarget] = None
    frame_width: int = Field(default=1280, gt=0)
    frame_height: int = Field(default=720, gt=0)


class InpaintModelRecommendation(BaseModel):
    recommended: InpaintModelSpec
    alternatives: List[InpaintModelSpec] = Field(default_factory=list)
    reasons: List[str] = Field(default_factory=list)


class InpaintHealthStatus(BaseModel):
    package: str = "ai-inpaint"
    domain: str = "6. Generative AI & Avatars"
    status: Literal["ok"] = "ok"
    registered_models: int
