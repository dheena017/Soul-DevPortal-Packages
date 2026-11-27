"""Public facade for workspace-ai-dubbing."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_atempo_chain,
    build_ffmpeg_mix_plan,
    export_srt,
    list_dubbing_models,
    parse_subtitles,
    plan_dubbing,
)
from internal.models import (  # noqa: E402
    DubbingModelSpec,
    DubbingPlanRequest,
    DubbingPlanResult,
    DubbingSegmentPlan,
    DubbingStage,
    FfmpegMixPlan,
    FfmpegMixRequest,
    SpeakerVoiceProfile,
    SubtitleExportRequest,
    SubtitleFormat,
    SubtitleParseRequest,
    TranscriptSegment,
)
from external.routes import router  # noqa: E402

__all__ = [
    "DubbingModelSpec",
    "DubbingPlanRequest",
    "DubbingPlanResult",
    "DubbingSegmentPlan",
    "DubbingStage",
    "FfmpegMixPlan",
    "FfmpegMixRequest",
    "SpeakerVoiceProfile",
    "SubtitleExportRequest",
    "SubtitleFormat",
    "SubtitleParseRequest",
    "TranscriptSegment",
    "build_atempo_chain",
    "build_ffmpeg_mix_plan",
    "export_srt",
    "list_dubbing_models",
    "parse_subtitles",
    "plan_dubbing",
    "router",
]
