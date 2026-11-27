"""Pydantic schemas for podcast-studio."""

from enum import Enum
from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class LoudnessPreset(str, Enum):
    PODCAST_STANDARD = "podcast_standard"      # -16 LUFS, -1.0 dBTP
    STREAMING_LOUD = "streaming_loud"          # -14 LUFS, -1.0 dBTP
    BROADCAST_EBU_R128 = "broadcast_ebu_r128"  # -23 LUFS, -1.0 dBTP


class LoudnessMeasurements(BaseModel):
    input_i: float
    input_tp: float
    input_lra: float
    input_thresh: float
    target_offset: float = 0.0


class MasteringRequest(BaseModel):
    input_path: str
    output_path: str
    preset: LoudnessPreset = LoudnessPreset.PODCAST_STANDARD
    target_lufs: Optional[float] = Field(default=None, ge=-30.0, le=-9.0)
    target_tp_db: float = Field(default=-1.0, ge=-3.0, le=0.0)
    target_lra: float = Field(default=11.0, ge=1.0, le=20.0)
    sample_rate_hz: int = Field(default=44100, ge=22050, le=48000)
    measured: Optional[LoudnessMeasurements] = None


class LoudnormTwoPassPlan(BaseModel):
    target_lufs: float
    target_tp_db: float
    target_lra: float
    pass1_filter: str
    pass1_cmd: List[str]
    pass2_filter: str
    pass2_cmd: List[str]
    linear_mode: bool


class ChapterMarker(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    start_sec: float = Field(..., ge=0.0)
    end_sec: Optional[float] = Field(default=None, gt=0.0)
    url: Optional[str] = None


class ChapterFormat(str, Enum):
    PODLOVE_JSON = "podlove_json"
    FFMETADATA = "ffmetadata"
    WEBVTT = "webvtt"


class ChapterExportResult(BaseModel):
    format: ChapterFormat
    chapter_count: int
    content: str
