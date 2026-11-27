"""Public facade for workspace-ai-video."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    get_health,
    get_model,
    list_models,
    recommend_video_model,
    snap_resolution,
    validate_generation_request,
)
from internal.models import (  # noqa: E402
    DeploymentTarget,
    SnapResolutionRequest,
    SnapResolutionResult,
    VideoGenRequest,
    VideoHealthStatus,
    VideoModelRecommendation,
    VideoModelRecommendationRequest,
    VideoModelSpec,
    VideoValidationResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "DeploymentTarget",
    "SnapResolutionRequest",
    "SnapResolutionResult",
    "VideoGenRequest",
    "VideoHealthStatus",
    "VideoModelRecommendation",
    "VideoModelRecommendationRequest",
    "VideoModelSpec",
    "VideoValidationResult",
    "get_health",
    "get_model",
    "list_models",
    "recommend_video_model",
    "router",
    "snap_resolution",
    "validate_generation_request",
]
