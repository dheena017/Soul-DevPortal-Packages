"""Pydantic schemas for physics-3d."""

from typing import List, Literal, Tuple
from pydantic import BaseModel, Field


class Vec3(BaseModel):
    x: float
    y: float
    z: float


class RigidBody3D(BaseModel):
    id: str
    position: Vec3
    velocity: Vec3 = Field(default_factory=lambda: Vec3(x=0.0, y=0.0, z=0.0))
    radius: float = 1.0
    mass: float = 1.0
    restitution: float = 0.7
    is_static: bool = False


class Ray3D(BaseModel):
    origin: Vec3
    direction: Vec3


class RaycastRequest(BaseModel):
    ray: Ray3D
    bodies: List[RigidBody3D]


class RayHit(BaseModel):
    body_id: str
    distance: float
    point: Vec3


class Sim3DRequest(BaseModel):
    bodies: List[RigidBody3D]
    dt: float = 0.016
    gravity: Vec3 = Field(default_factory=lambda: Vec3(x=0.0, y=-9.81, z=0.0))
    ground_y: float = 0.0


class Sim3DResult(BaseModel):
    bodies: List[RigidBody3D]
    contacts: List[Tuple[str, str]] = Field(default_factory=list)
    kinetic_energy: float


class Physics3DHealthStatus(BaseModel):
    package: str = "physics-3d"
    domain: str = "11. Game & 3D"
    status: Literal["ok"] = "ok"
    solver: str = "pure-python-rigid-sphere-v1"
