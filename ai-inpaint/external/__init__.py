"""Public facade for workspace-ai-inpaint."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_temporal_chunks,
    compute_region_area,
    get_health,
    list_inpaint_models,
    plan_inpaint_job,
    polygon_area,
    recommend_inpaint_model,
    render_mask_svg,
    stroke_to_mask_region,
)
from internal.models import (  # noqa: E402
    FrameChunk,
    InpaintHealthStatus,
    InpaintJobPlan,
    InpaintJobRequest,
    InpaintModelRecommendation,
    InpaintModelRecommendationRequest,
    InpaintModelSpec,
    InpaintTarget,
    KonvaStrokeRequest,
    MaskBBox,
    MaskPoint,
    MaskRegion,
    MaskShape,
    MaskSvgRequest,
    MaskSvgResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "FrameChunk",
    "InpaintHealthStatus",
    "InpaintJobPlan",
    "InpaintJobRequest",
    "InpaintModelRecommendation",
    "InpaintModelRecommendationRequest",
    "InpaintModelSpec",
    "InpaintTarget",
    "KonvaStrokeRequest",
    "MaskBBox",
    "MaskPoint",
    "MaskRegion",
    "MaskShape",
    "MaskSvgRequest",
    "MaskSvgResult",
    "build_temporal_chunks",
    "compute_region_area",
    "get_health",
    "list_inpaint_models",
    "plan_inpaint_job",
    "polygon_area",
    "recommend_inpaint_model",
    "render_mask_svg",
    "router",
    "stroke_to_mask_region",
]
