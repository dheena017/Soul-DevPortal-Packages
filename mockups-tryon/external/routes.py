"""FastAPI public router for @workspace/mockups-tryon."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import compute_mockup_placement, list_mockup_surfaces, plan_virtual_tryon
from internal.models import (
    MockupPlacementRequest,
    MockupPlacementResult,
    MockupSurface,
    TryOnPlan,
    TryOnRequest,
)

router = APIRouter(prefix="/api/mockups-tryon", tags=["mockups-tryon"])


@router.get("/surfaces", response_model=List[MockupSurface])
async def get_surfaces() -> List[MockupSurface]:
    """List supported e-commerce product mockup surfaces."""
    return list_mockup_surfaces()


@router.post("/plan-tryon", response_model=TryOnPlan)
async def create_tryon_plan(req: TryOnRequest) -> TryOnPlan:
    """Validate IDM-VTON virtual try-on inputs and target dimensions."""
    return plan_virtual_tryon(req)


@router.post("/place-artwork", response_model=MockupPlacementResult)
async def place_artwork(req: MockupPlacementRequest) -> MockupPlacementResult:
    """Compute artwork placement coordinates and effective print DPI on a mockup surface."""
    try:
        return compute_mockup_placement(req)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
