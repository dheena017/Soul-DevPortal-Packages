"""Pydantic schemas for bg-remover."""

from typing import List, Literal, Optional, Tuple
from pydantic import BaseModel, Field

SegmentationModel = Literal["u2net", "isnet-general-use", "rmbg-1.4", "modnet"]


class MattingConfig(BaseModel):
    model: SegmentationModel = "rmbg-1.4"
    alpha_matting: bool = True
    foreground_threshold: int = Field(default=240, ge=1, le=255)
    background_threshold: int = Field(default=10, ge=0, le=254)
    erode_px: int = Field(default=4, ge=0, le=40)
    feather_px: int = Field(default=2, ge=0, le=40)


class PlanMattingRequest(BaseModel):
    config: MattingConfig = Field(default_factory=MattingConfig)
    width: int = Field(..., gt=0, le=16384)
    height: int = Field(..., gt=0, le=16384)


class MattingPlan(BaseModel):
    valid: bool
    model: SegmentationModel
    input_size: Tuple[int, int]
    expected_memory_mb: float
    postprocess_ops: List[str]
    warnings: List[str] = Field(default_factory=list)
    errors: List[str] = Field(default_factory=list)


class AnalyzeMaskRequest(BaseModel):
    mask_rows: List[List[int]] = Field(..., min_length=1)
    threshold: int = Field(default=128, ge=0, le=255)


class MaskMetrics(BaseModel):
    width: int
    height: int
    total_pixels: int
    foreground_pixels: int
    foreground_ratio: float
    bounding_box: Optional[Tuple[int, int, int, int]] = None
