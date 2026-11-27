"""FastAPI public router for @workspace/ui-studio."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import (
    align_elements,
    detect_overlaps,
    get_health,
    snap_elements_to_grid,
)
from internal.models import (
    AlignRequest,
    CanvasElement,
    OverlapReport,
    SnapRequest,
    StudioHealthStatus,
)

router = APIRouter(prefix="/api/ui-studio", tags=["ui-studio"])


@router.get("/health", response_model=StudioHealthStatus)
async def health_check() -> StudioHealthStatus:
    """Report ui-studio service status."""
    return get_health()


@router.post("/snap", response_model=List[CanvasElement])
async def snap_endpoint(req: SnapRequest) -> List[CanvasElement]:
    """Snap canvas elements to a grid."""
    try:
        return snap_elements_to_grid(req.elements, req.grid_size)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/overlaps", response_model=OverlapReport)
async def overlaps_endpoint(elements: List[CanvasElement]) -> OverlapReport:
    """Detect overlapping elements and compute union bounding box."""
    return detect_overlaps(elements)


@router.post("/align", response_model=List[CanvasElement])
async def align_endpoint(req: AlignRequest) -> List[CanvasElement]:
    """Align canvas elements according to the requested alignment mode."""
    return align_elements(req.elements, req.mode)
