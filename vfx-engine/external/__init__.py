"""Public facade for workspace-vfx-engine."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_chromakey_spec,
    rgb_to_yuv,
    smooth_track_points,
    validate_mask_polygon,
)
from internal.models import (  # noqa: E402
    ChromakeyConfig,
    MaskPolygon,
    MaskValidationResult,
    RGBColor,
    SmoothTrackRequest,
    StabilizationPlan,
    TrackPoint,
    VFXFilterResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ChromakeyConfig",
    "MaskPolygon",
    "MaskValidationResult",
    "RGBColor",
    "SmoothTrackRequest",
    "StabilizationPlan",
    "TrackPoint",
    "VFXFilterResult",
    "build_chromakey_spec",
    "rgb_to_yuv",
    "router",
    "smooth_track_points",
    "validate_mask_polygon",
]
