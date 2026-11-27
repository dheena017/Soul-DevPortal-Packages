"""Pydantic schemas for audio-editor."""

from enum import Enum
from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class EffectType(str, Enum):
    GAIN = "gain"
    HIGHPASS = "highpass"
    LOWPASS = "lowpass"
    BANDPASS = "bandpass"
    COMPRESSOR = "compressor"
    LIMITER = "limiter"
    NOISE_GATE = "noise_gate"
    NORMALIZE = "normalize"
    REVERB = "reverb"
    DELAY = "delay"


class DSPNode(BaseModel):
    id: str
    effect: EffectType
    enabled: bool = True
    params: Dict[str, float] = Field(default_factory=dict)


class RegionSelection(BaseModel):
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    fade_in_sec: float = Field(default=0.0, ge=0.0)
    fade_out_sec: float = Field(default=0.0, ge=0.0)


class EditGraphRequest(BaseModel):
    source_duration_sec: float = Field(..., gt=0.0)
    sample_rate_hz: int = Field(default=48000, ge=8000, le=192000)
    channels: int = Field(default=2, ge=1, le=8)
    regions: List[RegionSelection] = Field(default_factory=list)
    dsp_chain: List[DSPNode] = Field(default_factory=list)
    output_format: str = "wav"
    input_path: str = "input.wav"
    output_path: Optional[str] = None


class RegionValidationResult(BaseModel):
    valid: bool
    output_duration_sec: float
    errors: List[str] = Field(default_factory=list)


class EditGraphPlan(BaseModel):
    valid: bool
    output_duration_sec: float
    ffmpeg_af_chain: str
    ffmpeg_filter_complex: str = ""
    ffmpeg_command_args: List[str] = Field(default_factory=list)
    pedalboard_stages: List[Dict[str, object]]
    estimated_peak_gain_db: float
    estimated_output_bytes: int = 0
    errors: List[str] = Field(default_factory=list)


class WaveformPeaksRequest(BaseModel):
    samples: List[float] = Field(..., min_length=1)
    num_buckets: int = Field(default=128, ge=1, le=4096)


class WaveformPeaksResult(BaseModel):
    num_buckets: int
    peaks_min: List[float]
    peaks_max: List[float]
    rms_buckets: List[float]
    peak_dbfs: float
    rms_dbfs: float
    clipped_samples: int


class SilenceDetectRequest(BaseModel):
    samples: List[float] = Field(..., min_length=1)
    sample_rate_hz: int = Field(default=48000, ge=100, le=192000)
    threshold_db: float = Field(default=-40.0, ge=-90.0, le=0.0)
    min_silence_sec: float = Field(default=0.25, gt=0.0, le=30.0)
    padding_sec: float = Field(default=0.05, ge=0.0, le=2.0)


class SilenceDetectResult(BaseModel):
    source_duration_sec: float
    silent_regions: List[RegionSelection]
    keep_regions: List[RegionSelection]
