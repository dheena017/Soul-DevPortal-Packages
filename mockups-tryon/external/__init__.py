"""Public facade for workspace-mockups-tryon."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    compute_mockup_placement,
    list_mockup_surfaces,
    plan_virtual_tryon,
)
from internal.models import (  # noqa: E402
    FitMode,
    GarmentCategory,
    MockupPlacementRequest,
    MockupPlacementResult,
    MockupSurface,
    TryOnPlan,
    TryOnRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "FitMode",
    "GarmentCategory",
    "MockupPlacementRequest",
    "MockupPlacementResult",
    "MockupSurface",
    "TryOnPlan",
    "TryOnRequest",
    "compute_mockup_placement",
    "list_mockup_surfaces",
    "plan_virtual_tryon",
    "router",
]
