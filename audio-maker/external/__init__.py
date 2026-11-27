"""Public facade for workspace-audio-maker."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    list_engine_specs,
    list_sfx_presets,
    list_voice_presets,
    plan_dialogue_job,
    plan_music_job,
    plan_tts_job,
    recommend_engine,
    validate_ssml_or_text,
)
from internal.models import (  # noqa: E402
    DialogueLine,
    DialoguePlanRequest,
    DialoguePlanResult,
    DialogueSegment,
    EngineRecommendRequest,
    EngineRecommendResult,
    EngineSpec,
    MusicEngine,
    MusicRequest,
    SSMLValidationResult,
    SfxPreset,
    SynthesisJobPlan,
    TTSEngine,
    TTSRequest,
    VoicePreset,
)
from external.routes import router  # noqa: E402

__all__ = [
    "DialogueLine",
    "DialoguePlanRequest",
    "DialoguePlanResult",
    "DialogueSegment",
    "EngineRecommendRequest",
    "EngineRecommendResult",
    "EngineSpec",
    "MusicEngine",
    "MusicRequest",
    "SSMLValidationResult",
    "SfxPreset",
    "SynthesisJobPlan",
    "TTSEngine",
    "TTSRequest",
    "VoicePreset",
    "list_engine_specs",
    "list_sfx_presets",
    "list_voice_presets",
    "plan_dialogue_job",
    "plan_music_job",
    "plan_tts_job",
    "recommend_engine",
    "router",
    "validate_ssml_or_text",
]
