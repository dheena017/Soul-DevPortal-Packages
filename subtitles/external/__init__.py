"""Public facade for workspace-subtitles."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    check_readability,
    group_karaoke_words,
    parse_srt,
    parse_vtt,
    serialize_srt,
    serialize_vtt,
)
from internal.models import (  # noqa: E402
    ConvertSubtitleRequest,
    ConvertSubtitleResponse,
    KaraokeGroupRequest,
    ReadabilityIssue,
    ReadabilityReport,
    SubtitleCue,
    WordTimestamp,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ConvertSubtitleRequest",
    "ConvertSubtitleResponse",
    "KaraokeGroupRequest",
    "ReadabilityIssue",
    "ReadabilityReport",
    "SubtitleCue",
    "WordTimestamp",
    "check_readability",
    "group_karaoke_words",
    "parse_srt",
    "parse_vtt",
    "router",
    "serialize_srt",
    "serialize_vtt",
]
