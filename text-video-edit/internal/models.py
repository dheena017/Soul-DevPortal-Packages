"""Pydantic schemas for text-video-edit."""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class EDLAction(str, Enum):
    KEEP = "keep"
    CUT = "cut"


class WordToken(BaseModel):
    word: str = Field(min_length=1)
    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    speaker: Optional[str] = None


class TimeRange(BaseModel):
    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    duration_sec: float = Field(gt=0.0)


class EDLCutEntry(BaseModel):
    index: int = Field(ge=0)
    action: EDLAction
    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    text: str


class TranscriptEditRequest(BaseModel):
    original_words: List[WordToken] = Field(min_length=1)
    edited_text: str = Field(min_length=1)
    padding_sec: float = Field(default=0.05, ge=0.0, le=1.0)
    min_gap_merge_sec: float = Field(default=0.15, ge=0.0, le=2.0)


class TextVideoEditPlan(BaseModel):
    kept_ranges: List[TimeRange]
    cut_ranges: List[TimeRange]
    edl_entries: List[EDLCutEntry]
    original_duration_sec: float
    edited_duration_sec: float
    time_saved_sec: float
    ffmpeg_select_filter: str
    ffmpeg_aselect_filter: str
    ffmpeg_filter_complex: str
