"""Public facade for workspace-stem-splitter."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    compile_stem_mixdown,
    list_model_capabilities,
    plan_separation,
)
from internal.models import (  # noqa: E402
    MixdownPlan,
    SeparationModel,
    SeparationPlan,
    SeparationRequest,
    StemMixChannel,
    StemName,
)
from external.routes import router  # noqa: E402

__all__ = [
    "MixdownPlan",
    "SeparationModel",
    "SeparationPlan",
    "SeparationRequest",
    "StemMixChannel",
    "StemName",
    "compile_stem_mixdown",
    "list_model_capabilities",
    "plan_separation",
    "router",
]
