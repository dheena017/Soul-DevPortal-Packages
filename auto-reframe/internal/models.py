"""Pydantic schemas for auto-reframe."""

from enum import Enum
from typing import List
from pydantic import BaseModel, Field


class TargetAspectRatio(str, Enum):
    VERTICAL_9_16 = "9:16"
    SQUARE_1_1 = "1:1"
    PORTRAIT_4_5 = "4:5"
    CLASSIC_4_3 = "4:3"
    LANDSCAPE_16_9 = "16:9"


class SubjectBBox(BaseModel):
    frame_index: int = Field(default=0, ge=0)
    x: int = Field(ge=0)
    y: int = Field(ge=0)
    width: int = Field(gt=0)
    height: int = Field(gt=0)
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    label: str = "person"


class ReframeRequest(BaseModel):
    source_width: int = Field(gt=0)
    source_height: int = Field(gt=0)
    target_aspect: TargetAspectRatio = TargetAspectRatio.VERTICAL_9_16
    subjects: List[SubjectBBox] = Field(default_factory=list)
    smoothing_window: int = Field(default=3, ge=1, le=31)


class CropKeyframe(BaseModel):
    frame_index: int
    crop_x: int
    crop_y: int
    crop_w: int
    crop_h: int


class ReframePlan(BaseModel):
    source_width: int
    source_height: int
    target_aspect: TargetAspectRatio
    crop_w: int
    crop_h: int
    average_crop_x: int
    average_crop_y: int
    keyframes: List[CropKeyframe]
    ffmpeg_crop_filter: str
