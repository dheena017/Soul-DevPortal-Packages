"""Public facade for workspace-vector-draw."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_cubic_bezier_path,
    build_svg_document,
    sanitize_svg,
)
from internal.models import (  # noqa: E402
    BezierPathRequest,
    CirclePrimitive,
    PathPrimitive,
    RectPrimitive,
    SVGDocumentSpec,
    SanitizeSVGRequest,
    SanitizeSVGResult,
    ViewBox,
)
from external.routes import router  # noqa: E402

__all__ = [
    "BezierPathRequest",
    "CirclePrimitive",
    "PathPrimitive",
    "RectPrimitive",
    "SVGDocumentSpec",
    "SanitizeSVGRequest",
    "SanitizeSVGResult",
    "ViewBox",
    "build_cubic_bezier_path",
    "build_svg_document",
    "router",
    "sanitize_svg",
]
