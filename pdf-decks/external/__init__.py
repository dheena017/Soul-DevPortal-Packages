"""Public facade for workspace-pdf-decks."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    compile_deck_html,
    list_page_sizes,
    plan_deck_export,
)
from internal.models import (  # noqa: E402
    DeckRenderPlan,
    DeckRequest,
    HTMLCompileResult,
    PageSize,
    SlideLayout,
    SlideSpec,
)
from external.routes import router  # noqa: E402

__all__ = [
    "DeckRenderPlan",
    "DeckRequest",
    "HTMLCompileResult",
    "PageSize",
    "SlideLayout",
    "SlideSpec",
    "compile_deck_html",
    "list_page_sizes",
    "plan_deck_export",
    "router",
]
