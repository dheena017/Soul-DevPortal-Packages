"""FastAPI public router for @workspace/game-2d."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import detect_aabb_collisions, get_health, step_2d_world
from internal.models import (
    AABBBody,
    CollisionPair2D,
    Game2DHealthStatus,
    Step2DRequest,
    Step2DResult,
)

router = APIRouter(prefix="/api/game-2d", tags=["game-2d"])


@router.get("/health", response_model=Game2DHealthStatus)
async def health_check() -> Game2DHealthStatus:
    """Report game-2d service status."""
    return get_health()


@router.post("/step", response_model=Step2DResult)
async def step_endpoint(req: Step2DRequest) -> Step2DResult:
    """Advance 2D physics world by one timestep."""
    try:
        return step_2d_world(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/collisions", response_model=List[CollisionPair2D])
async def collisions_endpoint(bodies: List[AABBBody]) -> List[CollisionPair2D]:
    """Detect pairwise AABB collisions."""
    return detect_aabb_collisions(bodies)
