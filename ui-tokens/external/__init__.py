"""Public facade for workspace-ui-tokens."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    export_css_variables,
    get_health,
    merge_token_sets,
    resolve_token_set,
    to_css_var_name,
)
from internal.models import (  # noqa: E402
    CssExportResponse,
    DesignToken,
    ResolvedToken,
    ResolveTokensResponse,
    ThemeMode,
    TokenSet,
    TokensHealthStatus,
    TokenType,
)
from external.routes import router  # noqa: E402

__all__ = [
    "CssExportResponse",
    "DesignToken",
    "ResolvedToken",
    "ResolveTokensResponse",
    "ThemeMode",
    "TokenSet",
    "TokenType",
    "TokensHealthStatus",
    "export_css_variables",
    "get_health",
    "merge_token_sets",
    "resolve_token_set",
    "router",
    "to_css_var_name",
]
