"""Public facade for workspace-bg-remover."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import analyze_alpha_mask, plan_background_removal  # noqa: E402
from internal.models import (  # noqa: E402
    AnalyzeMaskRequest,
    MaskMetrics,
    MattingConfig,
    MattingPlan,
    PlanMattingRequest,
    SegmentationModel,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AnalyzeMaskRequest",
    "MaskMetrics",
    "MattingConfig",
    "MattingPlan",
    "PlanMattingRequest",
    "SegmentationModel",
    "analyze_alpha_mask",
    "plan_background_removal",
    "router",
]
