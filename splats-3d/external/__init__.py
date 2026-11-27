"""Public facade for workspace-splats-3d."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import analyze_splat_cloud, generate_orbit_path, parse_ply_header  # noqa: E402
from internal.models import (  # noqa: E402
    AnalyzeSplatsRequest,
    CameraOrbitRequest,
    CameraPose,
    GaussianSplat,
    PLYHeaderInfo,
    PLYProperty,
    ParsePLYHeaderRequest,
    SplatSceneStats,
    Vec3,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AnalyzeSplatsRequest",
    "CameraOrbitRequest",
    "CameraPose",
    "GaussianSplat",
    "PLYHeaderInfo",
    "PLYProperty",
    "ParsePLYHeaderRequest",
    "SplatSceneStats",
    "Vec3",
    "analyze_splat_cloud",
    "generate_orbit_path",
    "parse_ply_header",
    "router",
]
