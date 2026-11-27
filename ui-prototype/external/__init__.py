"""Public facade for workspace-ui-prototype."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_flow_graph,
    get_health,
    validate_prototype_flow,
)
from internal.models import (  # noqa: E402
    ComponentNode,
    FlowGraphResponse,
    IssueSeverity,
    LayoutKind,
    PrototypeFlow,
    PrototypeHealthStatus,
    PrototypeScreen,
    PrototypeValidationReport,
    ScreenTransition,
    ValidationIssue,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ComponentNode",
    "FlowGraphResponse",
    "IssueSeverity",
    "LayoutKind",
    "PrototypeFlow",
    "PrototypeHealthStatus",
    "PrototypeScreen",
    "PrototypeValidationReport",
    "ScreenTransition",
    "ValidationIssue",
    "build_flow_graph",
    "get_health",
    "router",
    "validate_prototype_flow",
]
