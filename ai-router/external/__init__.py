"""Public facade for workspace-ai-router."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    RouteHealthTracker,
    build_capability_report as get_capabilities,
    check_provider_keys,
    plan_route,
)
from internal.models import (  # noqa: E402
    AITaskModality,
    CapabilityReport,
    ProviderHealthMetrics,
    RouteOutcomeRequest,
    RoutePlanRequest,
    RoutePlanResult,
    RouteTarget,
    RoutingStrategy,
)
from internal.router_engine import resolve_route  # noqa: E402
from external.routes import router  # noqa: E402

__all__ = [
    "AITaskModality",
    "CapabilityReport",
    "ProviderHealthMetrics",
    "RouteHealthTracker",
    "RouteOutcomeRequest",
    "RoutePlanRequest",
    "RoutePlanResult",
    "RouteTarget",
    "RoutingStrategy",
    "check_provider_keys",
    "get_capabilities",
    "plan_route",
    "resolve_route",
    "router",
]
