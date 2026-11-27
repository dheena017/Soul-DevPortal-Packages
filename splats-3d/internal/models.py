"""Pydantic schemas for splats-3d (3D Gaussian Splatting)."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class Vec3(BaseModel):
    x: float
    y: float
    z: float


class GaussianSplat(BaseModel):
    position: Vec3
    scale: Vec3 = Field(default_factory=lambda: Vec3(x=1.0, y=1.0, z=1.0))
    opacity: float = Field(default=1.0, ge=0.0, le=1.0)
    color_dc: Vec3 = Field(default_factory=lambda: Vec3(x=0.5, y=0.5, z=0.5))


class PLYProperty(BaseModel):
    name: str
    dtype: str


class PLYHeaderInfo(BaseModel):
    format: str
    vertex_count: int
    properties: List[PLYProperty]
    has_gaussian_attributes: bool
    sh_degree: int


class SplatSceneStats(BaseModel):
    splat_count: int
    bounds_min: Vec3
    bounds_max: Vec3
    centroid: Vec3
    bounding_radius: float
    mean_opacity: float
    mean_scale: float


class CameraOrbitRequest(BaseModel):
    center: Vec3 = Field(default_factory=lambda: Vec3(x=0.0, y=0.0, z=0.0))
    radius: float = Field(default=3.0, gt=0.0)
    elevation_deg: float = Field(default=15.0, ge=-89.0, le=89.0)
    num_frames: int = Field(default=24, ge=2, le=360)
    fov_deg: float = Field(default=50.0, gt=1.0, lt=179.0)


class CameraPose(BaseModel):
    frame_index: int
    position: Vec3
    target: Vec3
    up: Vec3
    fov_deg: float


class AnalyzeSplatsRequest(BaseModel):
    splats: List[GaussianSplat] = Field(..., min_length=1)


class ParsePLYHeaderRequest(BaseModel):
    header_text: str = Field(..., min_length=1)
