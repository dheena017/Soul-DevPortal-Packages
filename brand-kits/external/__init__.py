"""Public facade for workspace-brand-kits."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import BrandKitStore, generate_tailwind_theme, get_default_store  # noqa: E402
from internal.models import (  # noqa: E402
    BrandColor,
    BrandFonts,
    BrandKit,
    BrandKitCreate,
    BrandKitUpdate,
    TailwindThemeResponse,
)
from external.routes import router  # noqa: E402

__all__ = [
    "BrandColor",
    "BrandFonts",
    "BrandKit",
    "BrandKitCreate",
    "BrandKitStore",
    "BrandKitUpdate",
    "TailwindThemeResponse",
    "generate_tailwind_theme",
    "get_default_store",
    "router",
]
