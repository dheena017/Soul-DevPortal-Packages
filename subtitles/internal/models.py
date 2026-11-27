"""Pydantic schemas for subtitles."""

from typing import List, Literal
from pydantic import BaseModel, Field, model_validator


class WordTimestamp(BaseModel):
    word: str = Field(..., min_length=1)
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)

    @model_validator(mode="after")
    def _check_order(self) -> "WordTimestamp":
        if self.end_sec <= self.start_sec:
            raise ValueError(f"Word '{self.word}' end_sec must be > start_sec")
        return self


class SubtitleCue(BaseModel):
    index: int = Field(..., ge=1)
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    text: str = Field(..., min_length=1)

    @model_validator(mode="after")
    def _check_order(self) -> "SubtitleCue":
        if self.end_sec <= self.start_sec:
            raise ValueError(f"Cue {self.index} end_sec must be > start_sec")
        return self


class ReadabilityIssue(BaseModel):
    cue_index: int
    cps: float
    duration_sec: float
    reason: str


class ReadabilityReport(BaseModel):
    total_cues: int
    avg_cps: float
    max_cps: float
    passed: bool
    issues: List[ReadabilityIssue] = Field(default_factory=list)


class ConvertSubtitleRequest(BaseModel):
    content: str = Field(..., min_length=1)
    source_format: Literal["srt", "vtt"]
    target_format: Literal["srt", "vtt"]


class ConvertSubtitleResponse(BaseModel):
    cue_count: int
    cues: List[SubtitleCue]
    output: str


class KaraokeGroupRequest(BaseModel):
    words: List[WordTimestamp] = Field(..., min_length=1)
    max_chars: int = Field(default=42, ge=10, le=120)
    max_duration_sec: float = Field(default=4.0, gt=0.5, le=15.0)
