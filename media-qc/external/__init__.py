"""Public facade for workspace-media-qc."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import get_health, inspect_media_qc  # noqa: E402
from internal.models import (  # noqa: E402
    MediaKind,
    MediaProbeInput,
    MediaQCHealthStatus,
    MediaQCReport,
    QCFinding,
    QCProfile,
    QCSeverity,
)
from external.routes import router  # noqa: E402

__all__ = [
    "MediaKind",
    "MediaProbeInput",
    "MediaQCHealthStatus",
    "MediaQCReport",
    "QCFinding",
    "QCProfile",
    "QCSeverity",
    "get_health",
    "inspect_media_qc",
    "router",
]
