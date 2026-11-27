"""Public facade for workspace-media-info."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import compute_aspect_ratio, parse_ffprobe_json  # noqa: E402
from internal.models import (  # noqa: E402
    AudioStreamSummary,
    FFprobePayload,
    MediaInfoReport,
    VideoStreamSummary,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AudioStreamSummary",
    "FFprobePayload",
    "MediaInfoReport",
    "VideoStreamSummary",
    "compute_aspect_ratio",
    "parse_ffprobe_json",
    "router",
]
