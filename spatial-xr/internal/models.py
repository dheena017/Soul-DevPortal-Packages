"""Pydantic schemas for spatial-xr (6DoF poses, raycasting, and perspective projection)."""

from typing import Optional
from pydantic import BaseModel, Field


class Vec3(BaseModel):
    x: float
    y: float
    z: float


class EulerAnglesDeg(BaseModel):
    roll: float = 0.0
    pitch: float = 0.0
    yaw: float = 0.0


class Quaternion(BaseModel):
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0
    w: float = 1.0


class Pose6DoF(BaseModel):
    position: Vec3 = Field(default_factory=lambda: Vec3(x=0.0, y=0.0, z=0.0))
    orientation: Quaternion = Field(default_factory=Quaternion)


class HitTestRay(BaseModel):
    origin: Vec3
    direction: Vec3


class PlaneTarget(BaseModel):
    point: Vec3
    normal: Vec3


class HitTestResult(BaseModel):
    hit: bool
    distance: Optional[float] = None
    hit_point: Optional[Vec3] = None


class ProjectPointRequest(BaseModel):
    point_world: Vec3
    camera_position: Vec3 = Field(default_factory=lambda: Vec3(x=0.0, y=0.0, z=0.0))
    fov_y_deg: float = Field(default=60.0, gt=1.0, lt=179.0)
    aspect_ratio: float = Field(default=16.0 / 9.0, gt=0.1)
    viewport_width: int = Field(default=1920, ge=1)
    viewport_height: int = Field(default=1080, ge=1)


class ProjectionResult(BaseModel):
    visible: bool
    ndc_x: float
    ndc_y: float
    pixel_x: float
    pixel_y: float
    depth: float
