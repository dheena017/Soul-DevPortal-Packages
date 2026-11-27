"""Public facade for workspace-gif-clipper."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import GIF_PRESETS, build_palette_gif_command  # noqa: E402
from internal.models import GifCommandSpec, GifExportConfig, GifPreset  # noqa: E402
from external.routes import router  # noqa: E402

__all__ = [
    "GIF_PRESETS",
    "GifCommandSpec",
    "GifExportConfig",
    "GifPreset",
    "build_palette_gif_command",
    "router",
]
