"""Public facade for workspace-game-2d."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    detect_aabb_collisions,
    get_health,
    step_2d_world,
)
from internal.models import (  # noqa: E402
    AABBBody,
    CollisionPair2D,
    Game2DHealthStatus,
    Step2DRequest,
    Step2DResult,
    Vec2,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AABBBody",
    "CollisionPair2D",
    "Game2DHealthStatus",
    "Step2DRequest",
    "Step2DResult",
    "Vec2",
    "detect_aabb_collisions",
    "get_health",
    "router",
    "step_2d_world",
]
