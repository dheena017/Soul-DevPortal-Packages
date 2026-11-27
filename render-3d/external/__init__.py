"""Public facade for workspace-render-3d."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_render_job,
    estimate_seconds_per_frame,
    list_render_presets,
)
from internal.models import (  # noqa: E402
    ColorTransform,
    DenoiseBackend,
    RenderEngine,
    RenderJobSpec,
    RenderPresetRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ColorTransform",
    "DenoiseBackend",
    "RenderEngine",
    "RenderJobSpec",
    "RenderPresetRequest",
    "build_render_job",
    "estimate_seconds_per_frame",
    "list_render_presets",
    "router",
]
