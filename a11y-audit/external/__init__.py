"""Public facade for workspace-a11y-audit."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    audit_dom_nodes,
    audit_html,
    evaluate_contrast,
    evaluate_contrast_matrix,
    get_health,
    parse_hex_rgb,
    relative_luminance,
    suggest_accessible_color,
)
from internal.models import (  # noqa: E402
    A11yAuditReport,
    A11yHealthStatus,
    A11yViolation,
    ContrastMatrixEntry,
    ContrastMatrixRequest,
    ContrastMatrixResult,
    ContrastRequest,
    ContrastResult,
    ContrastSuggestRequest,
    ContrastSuggestResult,
    DomNodeCheck,
    HtmlAuditRequest,
    ViolationSeverity,
    WcagLevel,
)
from external.routes import router  # noqa: E402

__all__ = [
    "A11yAuditReport",
    "A11yHealthStatus",
    "A11yViolation",
    "ContrastMatrixEntry",
    "ContrastMatrixRequest",
    "ContrastMatrixResult",
    "ContrastRequest",
    "ContrastResult",
    "ContrastSuggestRequest",
    "ContrastSuggestResult",
    "DomNodeCheck",
    "HtmlAuditRequest",
    "ViolationSeverity",
    "WcagLevel",
    "audit_dom_nodes",
    "audit_html",
    "evaluate_contrast",
    "evaluate_contrast_matrix",
    "get_health",
    "parse_hex_rgb",
    "relative_luminance",
    "router",
    "suggest_accessible_color",
]
