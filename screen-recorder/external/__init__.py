"""Public facade for workspace-screen-recorder."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_webm_to_mp4_remux,
    recommend_mediarecorder_profile,
)
from internal.models import (  # noqa: E402
    CaptureConstraints,
    MediaRecorderProfile,
    RemuxCommandSpec,
    RemuxRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "CaptureConstraints",
    "MediaRecorderProfile",
    "RemuxCommandSpec",
    "RemuxRequest",
    "build_webm_to_mp4_remux",
    "recommend_mediarecorder_profile",
    "router",
]
