"""Pydantic schemas for scriptwriter (Fountain screenplay parser & shot-list extractor)."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field

ElementType = Literal[
    "scene_heading",
    "action",
    "character",
    "dialogue",
    "parenthetical",
    "transition",
]


class ScriptElement(BaseModel):
    type: ElementType
    text: str
    line_number: int


class ParsedScreenplay(BaseModel):
    title: Optional[str] = None
    elements: List[ScriptElement]
    scene_count: int
    character_names: List[str]
    estimated_minutes: float


class ShotItem(BaseModel):
    scene_number: int
    slugline: str
    int_ext: str
    location: str
    time_of_day: str
    characters: List[str]
    suggested_shot: str
    action_summary: str


class ParseScriptRequest(BaseModel):
    fountain_text: str = Field(..., min_length=1)
    title: Optional[str] = None
