"""Pydantic schemas for color-luts."""

from typing import Dict, List, Literal, Optional, Tuple
from pydantic import BaseModel, Field


class CubeParseRequest(BaseModel):
    content: str = Field(..., min_length=1)


class CubeLUTMetadata(BaseModel):
    valid: bool
    title: str = ""
    lut_3d_size: int = 0
    domain_min: Tuple[float, float, float] = (0.0, 0.0, 0.0)
    domain_max: Tuple[float, float, float] = (1.0, 1.0, 1.0)
    entry_count: int = 0
    expected_entries: int = 0
    errors: List[str] = Field(default_factory=list)


class ColorGradeConfig(BaseModel):
    exposure: float = Field(default=0.0, ge=-3.0, le=3.0)
    contrast: float = Field(default=1.0, ge=0.0, le=3.0)
    saturation: float = Field(default=1.0, ge=0.0, le=3.0)
    gamma: float = Field(default=1.0, ge=0.1, le=4.0)
    lut_path: Optional[str] = None
    tone_map: Literal["none", "aces", "reinhard", "hable"] = "none"


class ColorFilterResult(BaseModel):
    ffmpeg_filter: str
    threejs_uniforms: Dict[str, object]
