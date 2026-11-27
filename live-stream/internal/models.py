"""Pydantic schemas for live-stream."""

from enum import Enum
from typing import Dict, List
from pydantic import BaseModel, Field


class RoomRole(str, Enum):
    HOST = "host"
    COHOST = "cohost"
    VIEWER = "viewer"


class RoomGrantRequest(BaseModel):
    room_name: str = Field(..., min_length=1, max_length=128)
    participant_identity: str = Field(..., min_length=1, max_length=128)
    role: RoomRole = RoomRole.VIEWER
    ttl_seconds: int = Field(default=3600, ge=60, le=86400)


class LiveKitGrantClaims(BaseModel):
    sub: str
    iss: str = "soul-devportal"
    exp: int
    video: Dict[str, object]


class ABRVariant(BaseModel):
    name: str
    width: int
    height: int
    video_bitrate_kbps: int
    audio_bitrate_kbps: int


class HLSLadderRequest(BaseModel):
    input_source: str = "rtmp://localhost:1935/live/stream"
    output_dir: str = "./hls_out"
    segment_duration_sec: int = Field(default=4, ge=1, le=10)
    include_1080p: bool = True
    include_720p: bool = True
    include_480p: bool = True


class HLSLadderPlan(BaseModel):
    variants: List[ABRVariant]
    master_playlist_preview: str
    ffmpeg_cmd: List[str]
