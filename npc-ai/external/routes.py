"""FastAPI public router for @workspace/npc-ai."""

from fastapi import APIRouter
from internal.engine import get_health, select_utility_action, tick_behavior_tree
from internal.models import (
    BTTickRequest,
    BTTickResult,
    NpcAIHealthStatus,
    UtilitySelectRequest,
    UtilitySelectResult,
)

router = APIRouter(prefix="/api/npc-ai", tags=["npc-ai"])


@router.get("/health", response_model=NpcAIHealthStatus)
async def health_check() -> NpcAIHealthStatus:
    """Report npc-ai service status."""
    return get_health()


@router.post("/tick", response_model=BTTickResult)
async def tick_endpoint(req: BTTickRequest) -> BTTickResult:
    """Execute one tick of an NPC Behavior Tree."""
    return tick_behavior_tree(req)


@router.post("/utility/select", response_model=UtilitySelectResult)
async def utility_select_endpoint(req: UtilitySelectRequest) -> UtilitySelectResult:
    """Score and select the highest-utility NPC action."""
    return select_utility_action(req)
