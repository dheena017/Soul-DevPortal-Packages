"""Public facade for workspace-podcast-studio."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_loudnorm_two_pass,
    export_chapters,
    list_loudness_presets,
)
from internal.models import (  # noqa: E402
    ChapterExportResult,
    ChapterFormat,
    ChapterMarker,
    LoudnessMeasurements,
    LoudnessPreset,
    LoudnormTwoPassPlan,
    MasteringRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ChapterExportResult",
    "ChapterFormat",
    "ChapterMarker",
    "LoudnessMeasurements",
    "LoudnessPreset",
    "LoudnormTwoPassPlan",
    "MasteringRequest",
    "build_loudnorm_two_pass",
    "export_chapters",
    "list_loudness_presets",
    "router",
]
