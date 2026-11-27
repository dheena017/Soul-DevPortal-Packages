"""Public facade for workspace-physics-3d."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    get_health,
    raycast_spheres,
    simulate_3d_step,
)
from internal.models import (  # noqa: E402
    Physics3DHealthStatus,
    Ray3D,
    RaycastRequest,
    RayHit,
    RigidBody3D,
    Sim3DRequest,
    Sim3DResult,
    Vec3,
)
from external.routes import router  # noqa: E402

__all__ = [
    "Physics3DHealthStatus",
    "Ray3D",
    "RayHit",
    "RaycastRequest",
    "RigidBody3D",
    "Sim3DRequest",
    "Sim3DResult",
    "Vec3",
    "get_health",
    "raycast_spheres",
    "router",
    "simulate_3d_step",
]
