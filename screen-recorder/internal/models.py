"""Pydantic schemas for screen-recorder."""

from typing import List, Literal
from pydantic import BaseModel, Field


class CaptureConstraints(BaseModel):
    width: int = Field(default=1920, ge=320, le=3840)
    height: int = Field(default=1080, ge=240, le=2160)
    fps: int = Field(default=30, ge=5, le=120)
    video_bitrate_kbps: int = Field(default=4000, ge=250, le=50000)
    audio_bitrate_kbps: int = Field(default=128, ge=32, le=512)
    include_system_audio: bool = True
    include_mic: bool = False
    preferred_codec: Literal["vp9", "vp8", "av1", "h264"] = "vp9"


class MediaRecorderProfile(BaseModel):
    mime_type: str
    video_bits_per_second: int
    audio_bits_per_second: int
    estimated_mb_per_min: float
    timeslice_ms: int


class RemuxRequest(BaseModel):
    input_webm: str = Field(..., min_length=1)
    output_mp4: str = Field(default="recording.mp4", min_length=1)
    video_codec: Literal["libx264", "copy"] = "libx264"
    audio_codec: Literal["aac", "copy"] = "aac"
    faststart: bool = True
    target_fps: int = Field(default=30, ge=1, le=120)


class RemuxCommandSpec(BaseModel):
    args: List[str]
    command_str: str
    reencodes_video: bool
