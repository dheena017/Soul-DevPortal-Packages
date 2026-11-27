"""Pydantic schemas for scene-3d."""

from typing import List, Optional
from pydantic import BaseModel, Field


class Vec3(BaseModel):
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0


class Quaternion(BaseModel):
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    w: float = 1.0


class Transform3D(BaseModel):
    position: Vec3 = Field(default_factory=Vec3)
    rotation_deg: Vec3 = Field(default_factory=Vec3)
    scale: Vec3 = Field(default_factory=lambda: Vec3(x=1.0, y=1.0, z=1.0))


class SceneNode(BaseModel):
    id: str
    name: str
    parent_id: Optional[str] = None
    transform: Transform3D = Field(default_factory=Transform3D)
    local_half_extents: Vec3 = Field(default_factory=lambda: Vec3(x=0.5, y=0.5, z=0.5))


class TRSMatrixResult(BaseModel):
    quaternion: Quaternion
    matrix_4x4: List[List[float]]


class BoundingBox3D(BaseModel):
    min_corner: Vec3
    max_corner: Vec3
    center: Vec3
    size: Vec3


class SceneGraphSummary(BaseModel):
    node_count: int
    max_depth: int
    world_bounds: BoundingBox3D
