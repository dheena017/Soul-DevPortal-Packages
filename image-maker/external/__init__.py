"""Public facade for workspace-image-maker."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import build_comfyui_workflow, render_canvas_svg  # noqa: E402
from internal.models import (  # noqa: E402
    CanvasComposition,
    CanvasLayer,
    ComfyWorkflowSpec,
    GenerationPrompt,
)
from external.routes import router  # noqa: E402

__all__ = [
    "CanvasComposition",
    "CanvasLayer",
    "ComfyWorkflowSpec",
    "GenerationPrompt",
    "build_comfyui_workflow",
    "render_canvas_svg",
    "router",
]
