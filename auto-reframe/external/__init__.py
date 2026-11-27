"""Public facade for workspace-auto-reframe."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import compute_crop_dimensions, compute_reframe_plan  # noqa: E402
from internal.models import (  # noqa: E402
    CropKeyframe,
    ReframePlan,
    ReframeRequest,
    SubjectBBox,
    TargetAspectRatio,
)
from external.routes import router  # noqa: E402

__all__ = [
    "CropKeyframe",
    "ReframePlan",
    "ReframeRequest",
    "SubjectBBox",
    "TargetAspectRatio",
    "compute_crop_dimensions",
    "compute_reframe_plan",
    "router",
]
