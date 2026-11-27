"""Pydantic schemas for motion-2d."""

from typing import Any, Dict, List, Literal, Optional, Union
from pydantic import BaseModel, Field

EasingType = Literal["linear", "ease_in", "ease_out", "ease_in_out", "cubic_bezier"]
PropValue = Union[float, List[float]]


class CubicBezier(BaseModel):
    p1x: float = Field(default=0.42, ge=0.0, le=1.0)
    p1y: float = Field(default=0.0)
    p2x: float = Field(default=0.58, ge=0.0, le=1.0)
    p2y: float = Field(default=1.0)


class Keyframe(BaseModel):
    time_sec: float = Field(..., ge=0.0)
    value: PropValue
    easing: EasingType = "linear"
    bezier: Optional[CubicBezier] = None


class AnimatedProperty(BaseModel):
    name: str = Field(..., min_length=1)
    keyframes: List[Keyframe] = Field(..., min_length=1)


class MotionLayer(BaseModel):
    id: str = Field(..., min_length=1)
    name: str = ""
    duration_sec: float = Field(..., gt=0.0, le=600.0)
    properties: List[AnimatedProperty] = Field(default_factory=list)


class EvaluateRequest(BaseModel):
    property: AnimatedProperty
    time_sec: float = Field(..., ge=0.0)


class EvaluateResponse(BaseModel):
    name: str
    time_sec: float
    value: PropValue


class SampleLayerRequest(BaseModel):
    layer: MotionLayer
    fps: int = Field(default=30, ge=1, le=240)


class SampledFrame(BaseModel):
    frame: int
    time_sec: float
    values: Dict[str, PropValue]


class LottieValidationRequest(BaseModel):
    payload: Dict[str, Any]


class LottieSummary(BaseModel):
    valid: bool
    version: str = ""
    width: int = 0
    height: int = 0
    fps: float = 0.0
    duration_sec: float = 0.0
    layer_count: int = 0
    errors: List[str] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)
