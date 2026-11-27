"""Public facade for workspace-ui-studio."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    align_elements,
    compute_bounding_box,
    detect_overlaps,
    get_health,
    snap_elements_to_grid,
)
from internal.models import (  # noqa: E402
    AlignMode,
    AlignRequest,
    BoundingBox,
    CanvasElement,
    ElementKind,
    OverlapReport,
    SnapRequest,
    StudioHealthStatus,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AlignMode",
    "AlignRequest",
    "BoundingBox",
    "CanvasElement",
    "ElementKind",
    "OverlapReport",
    "SnapRequest",
    "StudioHealthStatus",
    "align_elements",
    "compute_bounding_box",
    "detect_overlaps",
    "get_health",
    "router",
    "snap_elements_to_grid",
]
