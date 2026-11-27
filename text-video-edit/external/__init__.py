"""Public facade for workspace-text-video-edit."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import build_ffmpeg_select_expr, diff_transcript_to_edl  # noqa: E402
from internal.models import (  # noqa: E402
    EDLAction,
    EDLCutEntry,
    TextVideoEditPlan,
    TimeRange,
    TranscriptEditRequest,
    WordToken,
)
from external.routes import router  # noqa: E402

__all__ = [
    "EDLAction",
    "EDLCutEntry",
    "TextVideoEditPlan",
    "TimeRange",
    "TranscriptEditRequest",
    "WordToken",
    "build_ffmpeg_select_expr",
    "diff_transcript_to_edl",
    "router",
]
