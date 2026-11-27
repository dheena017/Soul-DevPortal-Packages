"""Pydantic schemas for ai-avatars."""

from enum import Enum
from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class AvatarEngineTarget(str, Enum):
    LOCAL = "local"
    CLOUD = "cloud"


class EmotionTag(str, Enum):
    NEUTRAL = "neutral"
    HAPPY = "happy"
    SERIOUS = "serious"
    EXCITED = "excited"
    EMPATHETIC = "empathetic"


class LipSyncModelSpec(BaseModel):
    id: str
    name: str
    target: AvatarEngineTarget
    min_face_px: int = Field(gt=0)
    supports_full_head_pose: bool = False
    min_vram_gb: float = 0.0
    max_duration_sec: float = Field(gt=0.0)


class VisemeCue(BaseModel):
    viseme: str
    start_ms: int = Field(ge=0)
    end_ms: int = Field(ge=0)
    mouth_open: float = Field(ge=0.0, le=1.0)
    jaw_width: float = Field(ge=0.0, le=1.0)


class AvatarRenderPlanRequest(BaseModel):
    script_text: str = Field(min_length=1, max_length=5000)
    model_id: str = "musetalk"
    voice_wpm: int = Field(default=150, ge=60, le=260)
    fps: int = Field(default=25, ge=15, le=60)
    emotion: EmotionTag = EmotionTag.NEUTRAL
    source_image_width: int = Field(default=1024, gt=0)
    source_image_height: int = Field(default=1024, gt=0)
    audio_duration_ms: Optional[int] = Field(default=None, gt=0)


class AvatarRenderPlan(BaseModel):
    valid: bool
    model_id: str
    total_frames: int
    duration_ms: int
    viseme_cues: List[VisemeCue]
    head_pose_amplitude: float
    blink_frames: List[int]
    estimated_vram_gb: float
    warnings: List[str] = Field(default_factory=list)


class AvatarModelRecommendationRequest(BaseModel):
    available_vram_gb: float = Field(default=8.0, ge=0.0)
    prefer_target: Optional[AvatarEngineTarget] = None
    requires_full_head_pose: bool = False
    duration_sec: float = Field(default=30.0, gt=0.0)
    source_image_width: int = Field(default=1024, gt=0)
    source_image_height: int = Field(default=1024, gt=0)


class AvatarModelRecommendation(BaseModel):
    recommended: LipSyncModelSpec
    alternatives: List[LipSyncModelSpec] = Field(default_factory=list)
    reasons: List[str] = Field(default_factory=list)


class VrmTrackRequest(BaseModel):
    script_text: str = Field(min_length=1, max_length=5000)
    duration_ms: int = Field(default=3000, gt=0)
    fps: int = Field(default=30, ge=15, le=60)
    emotion: EmotionTag = EmotionTag.NEUTRAL


class VrmKeyframe(BaseModel):
    time_ms: int = Field(ge=0)
    expressions: Dict[str, float] = Field(default_factory=dict)


class VrmExpressionTrack(BaseModel):
    fps: int
    duration_ms: int
    emotion: EmotionTag
    keyframes: List[VrmKeyframe] = Field(default_factory=list)


class AvatarHealthStatus(BaseModel):
    package: str = "ai-avatars"
    domain: str = "6. Generative AI & Avatars"
    status: Literal["ok"] = "ok"
    registered_models: int
