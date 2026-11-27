"""Public facade for workspace-image-upscaler."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import UPSCALE_MODELS, plan_tiled_upscale  # noqa: E402
from internal.models import (  # noqa: E402
    TileGridPlan,
    UpscaleModel,
    UpscaleModelInfo,
    UpscaleRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "TileGridPlan",
    "UPSCALE_MODELS",
    "UpscaleModel",
    "UpscaleModelInfo",
    "UpscaleRequest",
    "plan_tiled_upscale",
    "router",
]
