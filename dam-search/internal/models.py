"""Pydantic schemas for dam-search."""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field


class MediaType(str, Enum):
    IMAGE = "image"
    VIDEO = "video"
    AUDIO = "audio"
    MODEL_3D = "model_3d"
    DOCUMENT = "document"


class MediaAssetRecord(BaseModel):
    asset_id: str = Field(..., min_length=1)
    title: str = Field(..., min_length=1)
    media_type: MediaType
    tags: List[str] = Field(default_factory=list)
    embedding: List[float] = Field(..., min_length=2)
    width: Optional[int] = None
    height: Optional[int] = None
    duration_sec: Optional[float] = None


class HybridSearchRequest(BaseModel):
    query_embedding: List[float] = Field(..., min_length=2)
    required_tags: List[str] = Field(default_factory=list)
    media_type: Optional[MediaType] = None
    top_k: int = Field(default=10, ge=1, le=100)
    tag_boost: float = Field(default=0.15, ge=0.0, le=1.0)


class ScoredAssetResult(BaseModel):
    asset_id: str
    title: str
    media_type: MediaType
    tags: List[str]
    cosine_similarity: float
    tag_overlap_count: int
    hybrid_score: float


class SQLiteIndexStats(BaseModel):
    total_assets: int
    journal_mode: str
