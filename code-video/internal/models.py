"""Pydantic schemas for code-video (syntax-diff step generator & typing animation timeline)."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field

DiffOp = Literal["keep", "insert", "delete"]


class CodeLineDiff(BaseModel):
    op: DiffOp
    line_number_before: Optional[int] = None
    line_number_after: Optional[int] = None
    content: str


class CodeDiffRequest(BaseModel):
    before_code: str
    after_code: str
    language: str = "python"


class CodeDiffResult(BaseModel):
    language: str
    added_lines: int
    removed_lines: int
    unchanged_lines: int
    lines: List[CodeLineDiff]


class CodeSlideSpec(BaseModel):
    title: str
    code: str
    language: str = "python"
    hold_sec: float = Field(default=1.5, ge=0.0)


class TypingStep(BaseModel):
    slide_index: int
    title: str
    start_sec: float
    end_sec: float
    typed_chars: int
    highlighted_lines: List[int]
    diff_from_prev: List[CodeLineDiff]


class CodeTimelineRequest(BaseModel):
    slides: List[CodeSlideSpec] = Field(..., min_length=1)
    chars_per_sec: float = Field(default=35.0, gt=0.0)


class CodeTimeline(BaseModel):
    total_duration_sec: float
    steps: List[TypingStep]
