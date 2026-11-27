"""Public facade for workspace-video-editor."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_ffmpeg_trim_concat,
    format_timecode,
    parse_timecode,
    validate_edl,
)
from internal.models import (  # noqa: E402
    ClipItem,
    EDLValidationResult,
    FFmpegBuildRequest,
    FFmpegCommandSpec,
    TimecodeParseRequest,
    TimecodeParseResponse,
    TimelineEDL,
    TrackSpec,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ClipItem",
    "EDLValidationResult",
    "FFmpegBuildRequest",
    "FFmpegCommandSpec",
    "TimecodeParseRequest",
    "TimecodeParseResponse",
    "TimelineEDL",
    "TrackSpec",
    "build_ffmpeg_trim_concat",
    "format_timecode",
    "parse_timecode",
    "router",
    "validate_edl",
]
