"""Public facade for workspace-viewer-3d."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    list_format_capabilities,
    plan_format_conversion,
    plan_lod_chain,
)
from internal.models import (  # noqa: E402
    ConversionPlan,
    ConversionRequest,
    FormatCapability,
    LODLevel,
    LODPlanResult,
    MeshFormat,
    MeshStats,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ConversionPlan",
    "ConversionRequest",
    "FormatCapability",
    "LODLevel",
    "LODPlanResult",
    "MeshFormat",
    "MeshStats",
    "list_format_capabilities",
    "plan_format_conversion",
    "plan_lod_chain",
    "router",
]
