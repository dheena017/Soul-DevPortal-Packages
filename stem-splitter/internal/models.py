"""Pydantic schemas for stem-splitter."""

from enum import Enum
from typing import Dict, List
from pydantic import BaseModel, Field


class SeparationModel(str, Enum):
    HTDEMUCS = "htdemucs"
    HTDEMUCS_FT = "htdemucs_ft"
    HTDEMUCS_6S = "htdemucs_6s"
    MDX_EXTRA = "mdx_extra"


class StemName(str, Enum):
    VOCALS = "vocals"
    DRUMS = "drums"
    BASS = "bass"
    OTHER = "other"
    GUITAR = "guitar"
    PIANO = "piano"


class SeparationRequest(BaseModel):
    input_path: str
    duration_sec: float = Field(..., gt=0.0)
    model: SeparationModel = SeparationModel.HTDEMUCS
    stems: List[StemName] = Field(
        default_factory=lambda: [StemName.VOCALS, StemName.DRUMS, StemName.BASS, StemName.OTHER]
    )
    shifts: int = Field(default=1, ge=1, le=5)
    overlap: float = Field(default=0.25, ge=0.05, le=0.5)
    output_format: str = "wav"


class SeparationPlan(BaseModel):
    model: SeparationModel
    supported_stems: List[StemName]
    requested_stems: List[StemName]
    output_files: Dict[str, str]
    chunk_count: int
    estimated_vram_mb: int
    cli_args: List[str]
    warnings: List[str] = Field(default_factory=list)


class StemMixChannel(BaseModel):
    stem: StemName
    gain_db: float = Field(default=0.0, ge=-60.0, le=12.0)
    pan: float = Field(default=0.0, ge=-1.0, le=1.0)
    muted: bool = False
    solo: bool = False


class MixdownPlan(BaseModel):
    active_stems: List[StemName]
    channel_gains_linear: Dict[str, float]
    ffmpeg_filter_complex: str
