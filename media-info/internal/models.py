"""Pydantic schemas for media-info."""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class FFprobePayload(BaseModel):
    streams: List[Dict[str, Any]] = Field(default_factory=list)
    format: Dict[str, Any] = Field(default_factory=dict)


class VideoStreamSummary(BaseModel):
    index: int
    codec_name: str
    profile: Optional[str] = None
    width: int
    height: int
    aspect_ratio: str
    fps: float
    pix_fmt: Optional[str] = None
    bitrate_kbps: Optional[float] = None


class AudioStreamSummary(BaseModel):
    index: int
    codec_name: str
    sample_rate_hz: int
    channels: int
    channel_layout: Optional[str] = None
    bitrate_kbps: Optional[float] = None


class MediaInfoReport(BaseModel):
    filename: Optional[str] = None
    format_name: str
    duration_sec: float
    size_bytes: int
    overall_bitrate_kbps: float
    video_streams: List[VideoStreamSummary] = Field(default_factory=list)
    audio_streams: List[AudioStreamSummary] = Field(default_factory=list)
