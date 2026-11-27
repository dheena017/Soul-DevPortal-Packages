"""Pydantic schemas for ai-video."""

from enum import Enum
from typing import List, Literal, Optional
from pydantic import BaseModel, Field


class DeploymentTarget(str, Enum):
    LOCAL = "local"
    CLOUD = "cloud"


class VideoModelSpec(BaseModel):
    id: str
    name: str
    target: DeploymentTarget
    max_width: int = Field(gt=0)
    max_height: int = Field(gt=0)
    dimension_step: int = Field(default=16, ge=1)
    min_vram_gb: float = Field(default=0.0, ge=0.0)
    recommended_vram_gb: float = Field(default=0.0, ge=0.0)
    max_duration_sec: float = Field(gt=0.0)
    supported_fps: List[int]
    supports_i2v: bool = True
    cost_per_sec_usd: float = Field(default=0.0, ge=0.0)


class VideoGenRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)
    model_id: str
    width: int = Field(default=1280, gt=0)
    height: int = Field(default=720, gt=0)
    duration_sec: float = Field(default=5.0, gt=0.0)
    fps: int = Field(default=24, gt=0)
    seed: Optional[int] = Field(default=None, ge=0)
    image_url: Optional[str] = None
    available_vram_gb: Optional[float] = Field(default=None, ge=0.0)


class VideoValidationResult(BaseModel):
    valid: bool
    model_id: str
    target: DeploymentTarget
    errors: List[str] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)
    estimated_vram_gb: float = 0.0
    estimated_cost_usd: float = 0.0
    normalized_frames: int = 0


class SnapResolutionRequest(BaseModel):
    model_id: str = "ltx-2.5"
    target_width: int = Field(default=1280, gt=0)
    target_height: int = Field(default=720, gt=0)


class SnapResolutionResult(BaseModel):
    model_id: str
    width: int
    height: int
    dimension_step: int
    changed: bool


class VideoModelRecommendationRequest(BaseModel):
    available_vram_gb: float = Field(default=16.0, ge=0.0)
    max_cost_usd: Optional[float] = Field(default=None, ge=0.0)
    prefer_target: Optional[DeploymentTarget] = None
    duration_sec: float = Field(default=5.0, gt=0.0)
    width: int = Field(default=1280, gt=0)
    height: int = Field(default=720, gt=0)
    fps: int = Field(default=24, gt=0)
    requires_i2v: bool = False


class VideoModelRecommendation(BaseModel):
    recommended: VideoModelSpec
    alternatives: List[VideoModelSpec] = Field(default_factory=list)
    estimated_vram_gb: float = 0.0
    estimated_cost_usd: float = 0.0
    reasons: List[str] = Field(default_factory=list)


class VideoHealthStatus(BaseModel):
    package: str = "ai-video"
    domain: str = "6. Generative AI & Avatars"
    status: Literal["ok"] = "ok"
    registered_models: int
