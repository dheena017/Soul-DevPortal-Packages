"""Pydantic schemas for social-publish (multi-platform validator & payload formatter)."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field

SocialPlatform = Literal["youtube_shorts", "tiktok", "instagram_reels", "x_twitter", "linkedin"]


class PlatformSpec(BaseModel):
    platform: SocialPlatform
    max_duration_sec: float
    max_caption_chars: int
    max_hashtags: int
    recommended_aspect: str
    requires_title: bool


class PublishAssetSpec(BaseModel):
    width: int = Field(..., ge=1)
    height: int = Field(..., ge=1)
    duration_sec: float = Field(..., gt=0.0)
    size_mb: float = Field(default=10.0, gt=0.0)


class PublishPostRequest(BaseModel):
    title: Optional[str] = None
    caption: str = Field(..., min_length=1)
    hashtags: List[str] = Field(default_factory=list)
    asset: PublishAssetSpec
    platforms: List[SocialPlatform] = Field(..., min_length=1)


class PlatformValidationIssue(BaseModel):
    severity: Literal["error", "warning"]
    code: str
    message: str


class FormattedPost(BaseModel):
    platform: SocialPlatform
    ready: bool
    formatted_caption: str
    formatted_title: Optional[str] = None
    aspect_ratio: str
    issues: List[PlatformValidationIssue] = Field(default_factory=list)


class PublishPlan(BaseModel):
    all_ready: bool
    posts: List[FormattedPost]
