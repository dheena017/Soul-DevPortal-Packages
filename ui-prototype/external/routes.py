"""FastAPI public router for @workspace/ui-prototype."""

from fastapi import APIRouter
from internal.engine import build_flow_graph, get_health, validate_prototype_flow
from internal.models import (
    FlowGraphResponse,
    PrototypeFlow,
    PrototypeHealthStatus,
    PrototypeValidationReport,
)

router = APIRouter(prefix="/api/ui-prototype", tags=["ui-prototype"])


@router.get("/health", response_model=PrototypeHealthStatus)
async def health_check() -> PrototypeHealthStatus:
    """Report ui-prototype service status."""
    return get_health()


@router.post("/validate", response_model=PrototypeValidationReport)
async def validate_flow_endpoint(flow: PrototypeFlow) -> PrototypeValidationReport:
    """Validate a prototype flow tree and screen transitions."""
    return validate_prototype_flow(flow)


@router.post("/flow-graph", response_model=FlowGraphResponse)
async def flow_graph_endpoint(flow: PrototypeFlow) -> FlowGraphResponse:
    """Return screen adjacency graph for a prototype flow."""
    return build_flow_graph(flow)
