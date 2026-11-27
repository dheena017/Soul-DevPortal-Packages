"""Isolated internal unit tests for ai-router."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    RouteHealthTracker,
    build_capability_report,
    check_provider_keys,
    plan_route,
)
from internal.models import (
    AITaskModality,
    RouteOutcomeRequest,
    RoutePlanRequest,
    RoutingStrategy,
)


def test_routing_strategies() -> None:
    assert build_capability_report().package == "ai-router"
    keys = check_provider_keys()
    assert "fal-client" in keys

    local_plan = plan_route(RoutePlanRequest(modality=AITaskModality.VIDEO, strategy=RoutingStrategy.LOCAL_FIRST))
    assert local_plan.primary.target == "local"

    cost_plan = plan_route(RoutePlanRequest(modality=AITaskModality.LLM, strategy=RoutingStrategy.COST_OPTIMIZED))
    assert cost_plan.primary.estimated_cost_usd <= cost_plan.fallbacks[0].estimated_cost_usd


def test_circuit_breaker_failover() -> None:
    tracker = RouteHealthTracker(failure_threshold=2)
    tracker.record_outcome(RouteOutcomeRequest(provider="fal-client", success=False, latency_ms=500.0))
    tracker.record_outcome(RouteOutcomeRequest(provider="fal-client", success=False, latency_ms=600.0))
    assert tracker.is_circuit_open("fal-client") is True

    plan = plan_route(
        RoutePlanRequest(modality=AITaskModality.VIDEO, strategy=RoutingStrategy.QUALITY_FIRST),
        tracker=tracker,
    )
    assert plan.primary.provider != "fal-client"


if __name__ == "__main__":
    test_routing_strategies()
    test_circuit_breaker_failover()
    print("OK internal: ai-router")
