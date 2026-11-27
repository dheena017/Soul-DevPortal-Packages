"""Public facade for workspace-color-luts."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import build_color_grade_filter, parse_cube_lut  # noqa: E402
from internal.models import (  # noqa: E402
    ColorFilterResult,
    ColorGradeConfig,
    CubeLUTMetadata,
    CubeParseRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ColorFilterResult",
    "ColorGradeConfig",
    "CubeLUTMetadata",
    "CubeParseRequest",
    "build_color_grade_filter",
    "parse_cube_lut",
    "router",
]
