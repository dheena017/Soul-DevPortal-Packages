"""Public facade for workspace-core."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import build_capability_report as get_capabilities  # noqa: E402
from internal.models import CapabilityReport  # noqa: E402
from internal.sqlite_wal import configure_sqlite_wal, has_ffmpeg  # noqa: E402
from external.routes import router  # noqa: E402

__all__ = [
    "CapabilityReport",
    "configure_sqlite_wal",
    "get_capabilities",
    "has_ffmpeg",
    "router",
]
