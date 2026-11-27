"""Pydantic schemas for ai-dubbing."""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class DubbingStage(str, Enum):
    ASR = "asr"
    TTS = "tts"
    TRANSLATION = "translation"


class SubtitleFormat(str, Enum):
    SRT = "srt"
    VTT = "vtt"


class DubbingModelSpec(BaseModel):
    id: str
    name: str
    stage: DubbingStage
    languages: List[str]
    supports_voice_cloning: bool = False
    min_vram_gb: float = 0.0
    is_local: bool = True
    notes: str = ""


class SpeakerVoiceProfile(BaseModel):
    speaker_id: str = Field(min_length=1)
    voice_id: Optional[str] = None
    reference_audio: Optional[str] = None
    pitch_shift_semitones: float = Field(default=0.0, ge=-12.0, le=12.0)


class TranscriptSegment(BaseModel):
    id: str
    start_ms: int = Field(ge=0)
    end_ms: int = Field(gt=0)
    text: str = Field(min_length=1)
    speaker_id: str = "speaker_1"


class DubbingSegmentPlan(BaseModel):
    id: str
    speaker_id: str
    source_start_ms: int
    source_end_ms: int
    source_duration_ms: int
    target_text: str
    estimated_tts_ms: int
    dubbed_duration_ms: int
    overflow_ms: int = 0
    gap_before_ms: int = 0
    speed_ratio: float
    needs_time_stretch: bool
    ffmpeg_atempo_filter: str


class DubbingPlanRequest(BaseModel):
    segments: List[TranscriptSegment] = Field(min_length=1)
    source_lang: str = "en"
    target_lang: str = "es"
    asr_model: str = "faster-whisper"
    tts_model: str = "kokoro-82m"
    translation_model: str = "ai-router"
    voice_cloning: bool = False
    speaker_profiles: List[SpeakerVoiceProfile] = Field(default_factory=list)
    target_wpm: int = Field(default=145, ge=80, le=240)
    min_speed_ratio: float = Field(default=0.75, ge=0.5, le=1.0)
    max_speed_ratio: float = Field(default=1.45, ge=1.0, le=3.0)


class DubbingPlanResult(BaseModel):
    asr_model: str
    tts_model: str
    translation_model: str
    source_lang: str
    target_lang: str
    speakers: List[str] = Field(default_factory=list)
    segments: List[DubbingSegmentPlan]
    total_source_ms: int
    total_dubbed_ms: int
    total_overflow_ms: int = 0
    max_speed_ratio_used: float
    ffmpeg_filter_complex: str = ""
    warnings: List[str] = Field(default_factory=list)


class SubtitleParseRequest(BaseModel):
    content: str = Field(min_length=1)
    format: Optional[SubtitleFormat] = None
    default_speaker_id: str = "speaker_1"


class SubtitleExportRequest(BaseModel):
    segments: List[TranscriptSegment] = Field(min_length=1)
    include_speaker_prefix: bool = False


class FfmpegMixRequest(BaseModel):
    plan: DubbingPlanResult
    background_audio_input: Optional[str] = None
    output_path: str = "dubbed_output.mp4"
    duck_db: float = Field(default=-12.0, ge=-40.0, le=0.0)


class FfmpegMixPlan(BaseModel):
    filter_complex: str
    command_args: List[str]
    command_preview: str
