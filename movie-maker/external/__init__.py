"""Public facade for workspace-movie-maker."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    RESOLUTION_PRESETS,
    compile_render_plan,
    validate_storyboard,
)
from internal.models import (  # noqa: E402
    RenderPlan,
    Resolution,
    SceneLayer,
    SceneOffset,
    SceneSpec,
    SceneTransition,
    Storyboard,
    StoryboardValidation,
)
from external.routes import router  # noqa: E402

__all__ = [
    "RESOLUTION_PRESETS",
    "RenderPlan",
    "Resolution",
    "SceneLayer",
    "SceneOffset",
    "SceneSpec",
    "SceneTransition",
    "Storyboard",
    "StoryboardValidation",
    "compile_render_plan",
    "router",
    "validate_storyboard",
]
