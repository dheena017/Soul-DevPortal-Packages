"""FastAPI public router for @workspace/physics-3d."""

from typing import Optional
from fastapi import APIRouter, HTTPException
from internal.engine import get_health, raycast_spheres, simulate_3d_step
from internal.models import (
    Physics3DHealthStatus,
    RaycastRequest,
    RayHit,
    Sim3DRequest,
    Sim3DResult,
)

router = APIRouter(prefix="/api/physics-3d", tags=["physics-3d"])


@router.get("/health", response_model=Physics3DHealthStatus)
async def health_check() -> Physics3DHealthStatus:
    """Report physics-3d service status."""
    return get_health()


@router.post("/simulate", response_model=Sim3DResult)
async def simulate_endpoint(req: Sim3DRequest) -> Sim3DResult:
    """Advance 3D rigid-body sphere simulation by one step."""
    try:
        return simulate_3d_step(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/raycast", response_model=Optional[RayHit])
async def raycast_endpoint(req: RaycastRequest) -> Optional[RayHit]:
    """Cast a 3D ray against a scene of rigid spheres."""
    try:
        return raycast_spheres(req.ray, req.bodies)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
