"""Pydantic schemas for media-proxy (transcode profile planner & FFmpeg arg builder)."""

from typing import List, Literal
from pydantic import BaseModel, Field

ProxyPreset = Literal["edit_720p", "review_1080p", "mobile_480p", "prores_proxy"]


class SourceMediaSpec(BaseModel):
    width: int = Field(..., ge=16)
    height: int = Field(..., ge=16)
    duration_sec: float = Field(..., gt=0.0)
    fps: float = Field(default=24.0, gt=0.0)
    has_audio: bool = True


class ProxyPlanRequest(BaseModel):
    source: SourceMediaSpec
    preset: ProxyPreset = "edit_720p"


class ProxyProfilePlan(BaseModel):
    preset: ProxyPreset
    target_width: int
    target_height: int
    video_codec: str
    audio_codec: str
    video_bitrate_kbps: int
    audio_bitrate_kbps: int
    container: str
    estimated_size_mb: float


class FFmpegCommandRequest(BaseModel):
    source: SourceMediaSpec
    preset: ProxyPreset = "edit_720p"
    input_path: str = Field(..., min_length=1)
    output_path: str = Field(..., min_length=1)


class FFmpegCommandSpec(BaseModel):
    executable: str = "ffmpeg"
    args: List[str]
    plan: ProxyProfilePlan
