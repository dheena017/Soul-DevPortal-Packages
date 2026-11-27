"""Pydantic schemas for mockups-tryon."""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class GarmentCategory(str, Enum):
    UPPER_BODY = "upper_body"
    LOWER_BODY = "lower_body"
    DRESSES = "dresses"
    ACCESSORIES = "accessories"


class FitMode(str, Enum):
    CONTAIN = "contain"
    COVER = "cover"


class MockupSurface(BaseModel):
    id: str
    name: str
    canvas_width: int
    canvas_height: int
    print_x: int
    print_y: int
    print_width: int
    print_height: int
    physical_width_in: float
    min_recommended_dpi: int = 150


class TryOnRequest(BaseModel):
    model_image_w: int = Field(gt=0)
    model_image_h: int = Field(gt=0)
    garment_image_w: int = Field(gt=0)
    garment_image_h: int = Field(gt=0)
    category: GarmentCategory = GarmentCategory.UPPER_BODY
    guidance_scale: float = Field(default=2.0, ge=1.0, le=10.0)
    num_inference_steps: int = Field(default=30, ge=10, le=60)
    seed: Optional[int] = Field(default=None, ge=0)


class TryOnPlan(BaseModel):
    valid: bool
    engine: str = "IDM-VTON"
    target_width: int
    target_height: int
    aspect_mismatch_ratio: float
    estimated_vram_gb: float
    warnings: List[str] = Field(default_factory=list)


class MockupPlacementRequest(BaseModel):
    surface_id: str
    artwork_width: int = Field(gt=0)
    artwork_height: int = Field(gt=0)
    fit_mode: FitMode = FitMode.CONTAIN


class MockupPlacementResult(BaseModel):
    surface_id: str
    placed_x: int
    placed_y: int
    placed_width: int
    placed_height: int
    scale: float
    effective_dpi: float
    dpi_ok: bool
    warnings: List[str] = Field(default_factory=list)
