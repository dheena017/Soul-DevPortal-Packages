"""Public facade for workspace-npc-ai."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    get_health,
    select_utility_action,
    tick_behavior_tree,
)
from internal.models import (  # noqa: E402
    BTNode,
    BTNodeKind,
    BTNodeStatus,
    BTTickRequest,
    BTTickResult,
    Blackboard,
    CompareOp,
    NpcAIHealthStatus,
    UtilityAction,
    UtilitySelectRequest,
    UtilitySelectResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "BTNode",
    "BTNodeKind",
    "BTNodeStatus",
    "BTTickRequest",
    "BTTickResult",
    "Blackboard",
    "CompareOp",
    "NpcAIHealthStatus",
    "UtilityAction",
    "UtilitySelectRequest",
    "UtilitySelectResult",
    "get_health",
    "router",
    "select_utility_action",
    "tick_behavior_tree",
]
