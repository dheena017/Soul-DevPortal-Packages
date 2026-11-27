"""Core 2D AABB physics, collision detection, and game-loop stepper for game-2d."""

from typing import List
from .models import (
    AABBBody,
    CollisionPair2D,
    Game2DHealthStatus,
    Step2DRequest,
    Step2DResult,
)


def detect_aabb_collisions(bodies: List[AABBBody]) -> List[CollisionPair2D]:
    """Detect all pairwise AABB overlaps among 2D bodies."""
    collisions: List[CollisionPair2D] = []
    for i in range(len(bodies)):
        a = bodies[i]
        for j in range(i + 1, len(bodies)):
            b = bodies[j]
            ox = min(a.x + a.width, b.x + b.width) - max(a.x, b.x)
            oy = min(a.y + a.height, b.y + b.height) - max(a.y, b.y)
            if ox > 0.0 and oy > 0.0:
                collisions.append(
                    CollisionPair2D(
                        body_a=a.id,
                        body_b=b.id,
                        overlap_x=round(ox, 4),
                        overlap_y=round(oy, 4),
                    )
                )
    return collisions


def step_2d_world(req: Step2DRequest) -> Step2DResult:
    """Advance 2D bodies by dt using semi-implicit Euler integration and bounds clamping."""
    if req.dt <= 0:
        raise ValueError("dt must be positive")
    updated: List[AABBBody] = []
    for body in req.bodies:
        if body.is_static:
            updated.append(body.model_copy())
            continue
        vy = body.vy + req.gravity_y * req.dt
        vx = body.vx
        nx = body.x + vx * req.dt
        ny = body.y + vy * req.dt

        if nx < 0.0:
            nx = 0.0
            vx = abs(vx) * body.restitution
        elif nx + body.width > req.bounds_width:
            nx = max(0.0, req.bounds_width - body.width)
            vx = -abs(vx) * body.restitution

        if ny < 0.0:
            ny = 0.0
            vy = abs(vy) * body.restitution
        elif ny + body.height > req.bounds_height:
            ny = max(0.0, req.bounds_height - body.height)
            vy = -abs(vy) * body.restitution

        updated.append(
            body.model_copy(
                update={
                    "x": round(nx, 4),
                    "y": round(ny, 4),
                    "vx": round(vx, 4),
                    "vy": round(vy, 4),
                }
            )
        )

    collisions = detect_aabb_collisions(updated)
    return Step2DResult(bodies=updated, collisions=collisions, elapsed_dt=req.dt)


def get_health() -> Game2DHealthStatus:
    """Return service health metadata for game-2d."""
    return Game2DHealthStatus()
