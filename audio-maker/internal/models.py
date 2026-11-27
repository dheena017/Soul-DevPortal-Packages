"""Pydantic schemas for audio-maker."""

from enum import Enum
from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class TTSEngine(str, Enum):
    KOKORO_82M = "kokoro_82m"
    FISH_DRAMA_3 = "fish_drama_3"
    BREEZE_TTS_2 = "breeze_tts_2"
    CHATTERBOX = "chatterbox"


class MusicEngine(str, Enum):
    ACE_STEP_1_5 = "ace_step_1_5"
    MUSICGEN_LARGE = "musicgen_large"


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=20000)
    engine: TTSEngine = TTSEngine.KOKORO_82M
    voice_id: str = "af_heart"
    language: str = "en-US"
    speed: float = Field(default=1.0, ge=0.5, le=2.0)
    pitch_semitones: float = Field(default=0.0, ge=-12.0, le=12.0)
    reference_audio_path: Optional[str] = None
    is_ssml: bool = False
    sample_rate_hz: int = Field(default=24000, ge=16000, le=48000)


class MusicRequest(BaseModel):
    prompt: str = Field(..., min_length=3, max_length=1000)
    engine: MusicEngine = MusicEngine.ACE_STEP_1_5
    duration_sec: float = Field(default=15.0, ge=1.0, le=240.0)
    bpm: Optional[int] = Field(default=None, ge=40, le=220)
    musical_key: Optional[str] = None
    lyrics: Optional[str] = None
    guidance_scale: float = Field(default=3.5, ge=1.0, le=15.0)
    seed: Optional[int] = None


class SSMLValidationResult(BaseModel):
    valid: bool
    is_ssml: bool
    plain_text: str
    word_count: int
    break_total_ms: int
    estimated_duration_sec: float
    errors: List[str] = Field(default_factory=list)


class EngineSpec(BaseModel):
    id: str
    kind: str
    display_name: str
    native_sample_rate_hz: int
    supports_voice_cloning: bool
    supports_ssml: bool
    vram_mb: int


class SynthesisJobPlan(BaseModel):
    job_type: str
    engine: str
    chunks: List[str]
    chunk_count: int
    estimated_duration_sec: float
    sample_rate_hz: int
    estimated_vram_mb: int
    warnings: List[str] = Field(default_factory=list)
    metadata: Dict[str, str] = Field(default_factory=dict)


class VoicePreset(BaseModel):
    id: str
    engine: TTSEngine
    display_name: str
    language: str
    gender: Literal["female", "male", "neutral"]
    style: str


class DialogueLine(BaseModel):
    speaker: str = Field(..., min_length=1)
    text: str = Field(..., min_length=1, max_length=5000)
    voice_id: Optional[str] = None
    engine: Optional[TTSEngine] = None
    pause_after_ms: int = Field(default=350, ge=0, le=5000)


class DialoguePlanRequest(BaseModel):
    lines: List[DialogueLine] = Field(..., min_length=1)
    default_engine: TTSEngine = TTSEngine.KOKORO_82M
    default_voice_id: str = "af_heart"
    speed: float = Field(default=1.0, ge=0.5, le=2.0)


class DialogueSegment(BaseModel):
    index: int
    speaker: str
    engine: str
    voice_id: str
    text: str
    start_sec: float
    end_sec: float


class DialoguePlanResult(BaseModel):
    segment_count: int
    total_duration_sec: float
    speakers: List[str]
    segments: List[DialogueSegment]


class SfxPreset(BaseModel):
    id: str
    name: str
    category: Literal["ui", "sci-fi", "ambient", "impact"]
    oscillator_type: Literal["sine", "triangle", "sawtooth", "square"]
    frequency_hz: float
    duration_sec: float
    attack_sec: float
    decay_sec: float
    sustain: float
    release_sec: float
    filter_cutoff_hz: float


class EngineRecommendRequest(BaseModel):
    kind: Literal["tts", "music"] = "tts"
    max_vram_mb: Optional[int] = Field(default=None, ge=0)
    needs_voice_cloning: bool = False
    needs_ssml: bool = False
    needs_vocals: bool = False


class EngineRecommendResult(BaseModel):
    recommended: Optional[EngineSpec] = None
    alternatives: List[EngineSpec] = Field(default_factory=list)
    reason: str
