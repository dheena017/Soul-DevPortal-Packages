"""Pydantic schemas for stock-media."""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class MediaType(str, Enum):
    IMAGE = "image"
    VIDEO = "video"
    AUDIO = "audio"
    VECTOR = "vector"


class LicenseType(str, Enum):
    CC0 = "cc0"
    ROYALTY_FREE = "royalty_free"
    ATTRIBUTION_REQUIRED = "attribution_required"
    EDITORIAL = "editorial"


class Orientation(str, Enum):
    LANDSCAPE = "landscape"
    PORTRAIT = "portrait"
    SQUARE = "square"


class StockAsset(BaseModel):
    id: str
    title: str
    provider: str
    media_type: MediaType
    width: int = Field(ge=0)
    height: int = Field(ge=0)
    duration_sec: Optional[float] = None
    license_type: LicenseType
    attribution_text: str
    tags: List[str]
    url: str


class StockSearchRequest(BaseModel):
    query: str = ""
    media_type: Optional[MediaType] = None
    license_types: Optional[List[LicenseType]] = None
    min_width: int = Field(default=0, ge=0)
    min_height: int = Field(default=0, ge=0)
    orientation: Optional[Orientation] = None
    limit: int = Field(default=20, ge=1, le=100)


class StockSearchResponse(BaseModel):
    total: int
    items: List[StockAsset]


class AttributionBundle(BaseModel):
    asset_ids: List[str]
    markdown_credits: str
    html_credits: str
