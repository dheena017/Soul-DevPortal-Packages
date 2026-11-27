"""FastAPI public router for @workspace/spatial-xr."""

from fastapi import APIRouter
from pydantic import BaseModel
from internal.engine import (
    euler_to_quaternion,
    project_point_to_viewport,
    quaternion_to_euler,
    raycast_plane,
)
from internal.models import (
    EulerAnglesDeg,
    HitTestRay,
    HitTestResult,
    PlaneTarget,
    ProjectPointRequest,
    ProjectionResult,
    Quaternion,
)

router = APIRouter(prefix="/api/spatial-xr", tags=["spatial-xr"])


class RaycastRequest(BaseModel):
    ray: HitTestRay
    plane: PlaneTarget


@router.post("/convert/euler-to-quat", response_model=Quaternion)
async def convert_euler_to_quat(euler: EulerAnglesDeg) -> Quaternion:
    """Convert ZYX Euler angles (degrees) to a unit quaternion."""
    return euler_to_quaternion(euler)


@router.post("/convert/quat-to-euler", response_model=EulerAnglesDeg)
async def convert_quat_to_euler(quat: Quaternion) -> EulerAnglesDeg:
    """Convert a quaternion to ZYX Euler angles (degrees)."""
    return quaternion_to_euler(quat)


@router.post("/raycast", response_model=HitTestResult)
async def raycast_endpoint(req: RaycastRequest) -> HitTestResult:
    """Perform a 3D ray-plane intersection test."""
    return raycast_plane(req.ray, req.plane)


@router.post("/project", response_model=ProjectionResult)
async def project_endpoint(req: ProjectPointRequest) -> ProjectionResult:
    """Project a 3D world point to 2D viewport pixel coordinates."""
    return project_point_to_viewport(req)
