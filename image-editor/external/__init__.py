"""Public facade for workspace-image-editor."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import plan_image_transforms  # noqa: E402
from internal.models import (  # noqa: E402
    CropRect,
    FilterAdjustments,
    ResizeSpec,
    RotateFlipSpec,
    TransformPipeline,
    TransformPlan,
)
from external.routes import router  # noqa: E402

__all__ = [
    "CropRect",
    "FilterAdjustments",
    "ResizeSpec",
    "RotateFlipSpec",
    "TransformPipeline",
    "TransformPlan",
    "plan_image_transforms",
    "router",
]
