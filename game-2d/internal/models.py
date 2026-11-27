"""Pydantic schemas for game-2d."""

from typing import List, Literal, Tuple
from pydantic import BaseModel, Field


class Vec2(BaseModel):
    x: float
    y: float


class AABBBody(BaseModel):
    id: str
    x: float
    y: float
    width: float
    height: float
    vx: float = 0.0
    vy: float = 0.0
    restitution: float = 0.5
    is_static: bool = False


class Step2DRequest(BaseModel):
    bodies: List[AABBBody]
    dt: float = 0.016
    gravity_y: float = 980.0
    bounds_width: float = 800.0
    bounds_height: float = 600.0


class CollisionPair2D(BaseModel):
    body_a: str
    body_b: str
    overlap_x: float
    overlap_y: float


class Step2DResult(BaseModel):
    bodies: List[AABBBody]
    collisions: List[CollisionPair2D] = Field(default_factory=list)
    elapsed_dt: float


class Game2DHealthStatus(BaseModel):
    package: str = "game-2d"
    domain: str = "11. Game & 3D"
    status: Literal["ok"] = "ok"
    integrator: str = "semi-implicit-euler-aabb"
