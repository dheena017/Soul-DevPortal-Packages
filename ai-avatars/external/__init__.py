"""Public facade for workspace-ai-avatars."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    generate_viseme_cues,
    generate_vrm_expression_track,
    get_avatar_model,
    get_health,
    list_avatar_models,
    plan_avatar_render,
    recommend_avatar_model,
)
from internal.models import (  # noqa: E402
    AvatarEngineTarget,
    AvatarHealthStatus,
    AvatarModelRecommendation,
    AvatarModelRecommendationRequest,
    AvatarRenderPlan,
    AvatarRenderPlanRequest,
    EmotionTag,
    LipSyncModelSpec,
    VisemeCue,
    VrmExpressionTrack,
    VrmKeyframe,
    VrmTrackRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AvatarEngineTarget",
    "AvatarHealthStatus",
    "AvatarModelRecommendation",
    "AvatarModelRecommendationRequest",
    "AvatarRenderPlan",
    "AvatarRenderPlanRequest",
    "EmotionTag",
    "LipSyncModelSpec",
    "VisemeCue",
    "VrmExpressionTrack",
    "VrmKeyframe",
    "VrmTrackRequest",
    "generate_viseme_cues",
    "generate_vrm_expression_track",
    "get_avatar_model",
    "get_health",
    "list_avatar_models",
    "plan_avatar_render",
    "recommend_avatar_model",
    "router",
]
