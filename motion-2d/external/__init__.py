"""Public facade for workspace-motion-2d."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    evaluate_bezier,
    interpolate_property,
    sample_timeline,
    validate_lottie_payload,
)
from internal.models import (  # noqa: E402
    AnimatedProperty,
    CubicBezier,
    EvaluateRequest,
    EvaluateResponse,
    Keyframe,
    LottieSummary,
    LottieValidationRequest,
    MotionLayer,
    SampleLayerRequest,
    SampledFrame,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AnimatedProperty",
    "CubicBezier",
    "EvaluateRequest",
    "EvaluateResponse",
    "Keyframe",
    "LottieSummary",
    "LottieValidationRequest",
    "MotionLayer",
    "SampleLayerRequest",
    "SampledFrame",
    "evaluate_bezier",
    "interpolate_property",
    "router",
    "sample_timeline",
    "validate_lottie_payload",
]
