"""Pydantic schemas for video-transcoder."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field

HWAccelBackend = Literal["nvenc", "vaapi", "videotoolbox", "cpu"]
VideoCodec = Literal["h264", "hevc", "av1"]


class TranscodeProfile(BaseModel):
    input_path: str = Field(..., min_length=1)
    output_path: str = Field(default="output.mp4", min_length=1)
    hw_accel: HWAccelBackend = "cpu"
    codec: VideoCodec = "h264"
    quality_cq: int = Field(default=22, ge=0, le=51)
    preset: str = Field(default="medium", min_length=1)
    audio_bitrate_kbps: int = Field(default=160, ge=32, le=512)
    hls_segment_sec: Optional[int] = Field(default=None, ge=1, le=30)


class ABRLadderRung(BaseModel):
    label: str
    width: int
    height: int
    video_bitrate_kbps: int
    audio_bitrate_kbps: int


class TranscodeCommandSpec(BaseModel):
    encoder: str
    hw_accel: HWAccelBackend
    is_hls: bool
    args: List[str]
    command_str: str
