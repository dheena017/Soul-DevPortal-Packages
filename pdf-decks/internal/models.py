"""Pydantic schemas for pdf-decks."""

from enum import Enum
from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class PageSize(str, Enum):
    SLIDE_16_9 = "slide_16_9"
    A4_PORTRAIT = "a4_portrait"
    A4_LANDSCAPE = "a4_landscape"
    LETTER_PORTRAIT = "letter_portrait"


class SlideLayout(str, Enum):
    TITLE = "title"
    BULLETS = "bullets"
    TWO_COLUMN = "two_column"
    CODE_BLOCK = "code_block"


class SlideSpec(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    layout: SlideLayout = SlideLayout.BULLETS
    subtitle: Optional[str] = None
    bullets: List[str] = Field(default_factory=list)
    code: Optional[str] = None
    notes: Optional[str] = None


class DeckRequest(BaseModel):
    deck_title: str = Field(..., min_length=1, max_length=200)
    author: str = "Soul-DevPortal"
    page_size: PageSize = PageSize.SLIDE_16_9
    theme_accent_hex: str = "#6366f1"
    slides: List[SlideSpec] = Field(..., min_length=1)


class HTMLCompileResult(BaseModel):
    page_size: PageSize
    width_mm: float
    height_mm: float
    slide_count: int
    html: str


class DeckRenderPlan(BaseModel):
    page_size: PageSize
    width_mm: float
    height_mm: float
    slide_count: int
    weasyprint_css_page_rule: str
    estimated_pdf_kb: int
    estimated_pptx_kb: int
