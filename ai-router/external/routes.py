"""FastAPI public router for @workspace/ai-router."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import (
    RouteHealthTracker,
    build_capability_report,
    check_provider_keys,
    plan_route,
)
from internal.models import (
    CapabilityReport,
    ProviderHealthMetrics,
    RouteOutcomeRequest,
    RoutePlanRequest,
    RoutePlanResult,
)

router = APIRouter(prefix="/api/ai-router", tags=["ai-router"])
_TRACKER = RouteHealthTracker()


@router.get("/health", response_model=CapabilityReport)
async def health_check() -> CapabilityReport:
    """Report package readiness and installed optional engines."""
    return build_capability_report()


@router.get("/providers/status")
async def get_providers_status() -> dict:
    """Report configured API keys (boolean only) and circuit-breaker metrics."""
    return {
        "configured_keys": check_provider_keys(),
        "metrics": [m.model_dump() for m in _TRACKER.list_metrics()],
    }


@router.post("/route", response_model=RoutePlanResult)
async def route_endpoint(req: RoutePlanRequest) -> RoutePlanResult:
    """Resolve primary and fallback AI model route for a modality and strategy."""
    try:
        return plan_route(req, tracker=_TRACKER)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.post("/outcome", response_model=ProviderHealthMetrics)
async def record_outcome_endpoint(req: RouteOutcomeRequest) -> ProviderHealthMetrics:
    """Record a provider call outcome to update circuit breaker & latency stats."""
    return _TRACKER.record_outcome(req)


@router.get("/metrics", response_model=List[ProviderHealthMetrics])
async def list_metrics_endpoint() -> List[ProviderHealthMetrics]:
    """List latency and circuit-breaker health metrics per provider."""
    return _TRACKER.list_metrics()
