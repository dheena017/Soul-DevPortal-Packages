"""Pydantic schemas for audio-cleanup."""

from enum import Enum
from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class CleanupProfile(str, Enum):
    PODCAST_VOICE = "podcast_voice"
    STUDIO_DIALOGUE = "studio_dialogue"
    FIELD_RECORDING = "field_recording"
    AGGRESSIVE_DENOISE = "aggressive_denoise"
    BROADCAST_STREAM = "broadcast_stream"
    VOICE_MEMO = "voice_memo"


class NoiseFloorEstimate(BaseModel):
    noise_floor_dbfs: float
    speech_rms_dbfs: float
    estimated_snr_db: float
    recommended_profile: CleanupProfile
    recommended_attenuation_db: float
    needs_deepfilternet: bool


class CleanupConfig(BaseModel):
    profile: CleanupProfile = CleanupProfile.PODCAST_VOICE
    sample_rate_hz: int = Field(default=48000, ge=16000, le=96000)
    enable_rnnoise_prepass: bool = True
    enable_deepfilternet: bool = True
    attenuation_limit_db: float = Field(default=18.0, ge=3.0, le=40.0)
    highpass_cutoff_hz: float = Field(default=75.0, ge=20.0, le=200.0)
    deesser_strength: float = Field(default=0.35, ge=0.0, le=1.0)
    enable_dehum_notch: bool = False
    hum_freq_hz: float = Field(default=60.0, ge=45.0, le=65.0)
    target_rms_dbfs: Optional[float] = Field(default=None, ge=-30.0, le=-6.0)


class CleanupStage(BaseModel):
    name: str
    engine: str
    params: Dict[str, float | str | bool]


class CleanupPipelinePlan(BaseModel):
    profile: CleanupProfile
    sample_rate_hz: int
    stages: List[CleanupStage]
    ffmpeg_pre_filter: str
    estimated_latency_ms: float


class CleanupRecommendation(BaseModel):
    estimate: NoiseFloorEstimate
    config: CleanupConfig
    plan: CleanupPipelinePlan


class AudioMetrics(BaseModel):
    sample_rate_hz: int
    duration_sec: float
    rms_dbfs: float
    peak_dbfs: float
    noise_floor_dbfs: float
    estimated_snr_db: float
    dc_offset: float
    clipped_samples: int


class PcmProcessRequest(BaseModel):
    samples: List[float] = Field(min_length=1)
    sample_rate_hz: int = Field(default=48000, ge=16000, le=96000)
    config: Optional[CleanupConfig] = None


class PcmProcessResult(BaseModel):
    cleaned_samples: List[float]
    profile_used: CleanupProfile
    before: AudioMetrics
    after: AudioMetrics
    snr_gain_db: float


class CleanupJobRecord(BaseModel):
    id: int
    profile: str
    sample_rate_hz: int
    duration_sec: float
    before_snr_db: float
    after_snr_db: float
    snr_gain_db: float
    created_at: str


class AudioCleanupHealthStatus(BaseModel):
    package: str = "audio-cleanup"
    domain: str = "3. Audio & Music"
    status: Literal["ok"] = "ok"
    storage: str = "sqlite-wal"
