"""Public facade for workspace-scriptwriter."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import extract_shot_list, parse_fountain  # noqa: E402
from internal.models import (  # noqa: E402
    ElementType,
    ParseScriptRequest,
    ParsedScreenplay,
    ScriptElement,
    ShotItem,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ElementType",
    "ParseScriptRequest",
    "ParsedScreenplay",
    "ScriptElement",
    "ShotItem",
    "extract_shot_list",
    "parse_fountain",
    "router",
]
