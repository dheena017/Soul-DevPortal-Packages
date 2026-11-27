"""Public facade for workspace-spatial-xr."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    euler_to_quaternion,
    normalize_quaternion,
    project_point_to_viewport,
    quaternion_to_euler,
    raycast_plane,
)
from internal.models import (  # noqa: E402
    EulerAnglesDeg,
    HitTestRay,
    HitTestResult,
    PlaneTarget,
    Pose6DoF,
    ProjectPointRequest,
    ProjectionResult,
    Quaternion,
    Vec3,
)
from external.routes import router  # noqa: E402

__all__ = [
    "EulerAnglesDeg",
    "HitTestRay",
    "HitTestResult",
    "PlaneTarget",
    "Pose6DoF",
    "ProjectPointRequest",
    "ProjectionResult",
    "Quaternion",
    "Vec3",
    "euler_to_quaternion",
    "normalize_quaternion",
    "project_point_to_viewport",
    "quaternion_to_euler",
    "raycast_plane",
    "router",
]
