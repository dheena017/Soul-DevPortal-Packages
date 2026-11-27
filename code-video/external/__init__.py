"""Public facade for workspace-code-video."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import build_code_timeline, compute_code_diff  # noqa: E402
from internal.models import (  # noqa: E402
    CodeDiffRequest,
    CodeDiffResult,
    CodeLineDiff,
    CodeSlideSpec,
    CodeTimeline,
    CodeTimelineRequest,
    DiffOp,
    TypingStep,
)
from external.routes import router  # noqa: E402

__all__ = [
    "CodeDiffRequest",
    "CodeDiffResult",
    "CodeLineDiff",
    "CodeSlideSpec",
    "CodeTimeline",
    "CodeTimelineRequest",
    "DiffOp",
    "TypingStep",
    "build_code_timeline",
    "compute_code_diff",
    "router",
]
