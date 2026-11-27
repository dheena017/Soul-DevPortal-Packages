"""Pydantic schemas for brand-kits."""

import re
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator

_HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")


class BrandColor(BaseModel):
    name: str = Field(min_length=1, max_length=40)
    hex: str

    @field_validator("hex")
    @classmethod
    def validate_hex(cls, v: str) -> str:
        val = v.strip()
        if not _HEX_RE.match(val):
            raise ValueError(f"Invalid hex color '{v}'. Expected #RGB, #RRGGBB, or #RRGGBBAA.")
        return val.lower()


class BrandFonts(BaseModel):
    heading: str = "Inter, sans-serif"
    body: str = "Inter, sans-serif"
    mono: str = "JetBrains Mono, monospace"


class BrandKitCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    slug: str = Field(min_length=1, max_length=80)
    colors: List[BrandColor] = Field(default_factory=list)
    fonts: BrandFonts = Field(default_factory=BrandFonts)
    border_radius_px: int = Field(default=8, ge=0, le=64)
    logo_url: Optional[str] = None

    @field_validator("slug")
    @classmethod
    def validate_slug(cls, v: str) -> str:
        val = v.strip().lower()
        if not _SLUG_RE.match(val):
            raise ValueError("slug must contain only lowercase alphanumeric characters and hyphens")
        return val


class BrandKitUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    colors: Optional[List[BrandColor]] = None
    fonts: Optional[BrandFonts] = None
    border_radius_px: Optional[int] = Field(default=None, ge=0, le=64)
    logo_url: Optional[str] = None


class BrandKit(BaseModel):
    id: str
    name: str
    slug: str
    colors: List[BrandColor]
    fonts: BrandFonts
    border_radius_px: int
    logo_url: Optional[str] = None
    created_at: str
    updated_at: str


class TailwindThemeResponse(BaseModel):
    slug: str
    css: str
    token_count: int
