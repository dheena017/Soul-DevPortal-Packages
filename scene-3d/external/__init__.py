"""Public facade for workspace-scene-3d."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    compose_trs_matrix,
    compute_world_bounds,
    euler_to_quaternion,
)
from internal.models import (  # noqa: E402
    BoundingBox3D,
    Quaternion,
    SceneGraphSummary,
    SceneNode,
    TRSMatrixResult,
    Transform3D,
    Vec3,
)
from external.routes import router  # noqa: E402

__all__ = [
    "BoundingBox3D",
    "Quaternion",
    "SceneGraphSummary",
    "SceneNode",
    "TRSMatrixResult",
    "Transform3D",
    "Vec3",
    "compose_trs_matrix",
    "compute_world_bounds",
    "euler_to_quaternion",
    "router",
]
