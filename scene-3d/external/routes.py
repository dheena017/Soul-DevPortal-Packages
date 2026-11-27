"""FastAPI public router for @workspace/scene-3d."""

from typing import List
from fastapi import APIRouter, HTTPException

from internal.engine import compose_trs_matrix, compute_world_bounds, euler_to_quaternion
from internal.models import (
    Quaternion,
    SceneGraphSummary,
    SceneNode,
    TRSMatrixResult,
    Transform3D,
    Vec3,
)

router = APIRouter(prefix="/api/scene-3d", tags=["scene-3d"])


@router.post("/math/euler-to-quat", response_model=Quaternion)
async def convert_euler_to_quat(euler_deg: Vec3) -> Quaternion:
    """Convert XYZ Euler angles in degrees to a unit quaternion."""
    return euler_to_quaternion(euler_deg)


@router.post("/math/trs-matrix", response_model=TRSMatrixResult)
async def build_trs_matrix(transform: Transform3D) -> TRSMatrixResult:
    """Compose a 4x4 TRS matrix and quaternion from a 3D transform."""
    return compose_trs_matrix(transform)


@router.post("/scene/bounds", response_model=SceneGraphSummary)
async def evaluate_scene_bounds(nodes: List[SceneNode]) -> SceneGraphSummary:
    """Evaluate parent-child hierarchy transforms and return world AABB bounds."""
    try:
        return compute_world_bounds(nodes)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
