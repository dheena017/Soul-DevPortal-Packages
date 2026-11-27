"""Pydantic schemas for audio-analyzer."""

from typing import List
from pydantic import BaseModel, Field


class BeatAnalysisRequest(BaseModel):
    onset_times_sec: List[float] = Field(..., min_length=2)
    min_bpm: float = Field(default=60.0, ge=30.0, le=120.0)
    max_bpm: float = Field(default=180.0, ge=120.0, le=300.0)


class BeatGridResult(BaseModel):
    bpm: float
    beat_interval_sec: float
    confidence: float
    beat_times_sec: List[float]


class KeyAnalysisRequest(BaseModel):
    chroma_12: List[float] = Field(..., min_length=12, max_length=12)


class KeyEstimateResult(BaseModel):
    key: str
    mode: str
    correlation: float
    camelot_code: str


class SpectrumBin(BaseModel):
    freq_hz: float = Field(..., ge=0.0)
    magnitude: float = Field(..., ge=0.0)


class SpectralSummary(BaseModel):
    spectral_centroid_hz: float
    spectral_rolloff_85_hz: float
    spectral_flatness: float
    peak_freq_hz: float
