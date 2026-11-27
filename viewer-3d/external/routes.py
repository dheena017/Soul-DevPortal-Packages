"""FastAPI public router for @workspace/viewer-3d."""

from typing import List
from fastapi import APIRouter

from internal.engine import list_format_capabilities, plan_format_conversion, plan_lod_chain
from internal.models import (
    ConversionPlan,
    ConversionRequest,
    FormatCapability,
    LODPlanResult,
    MeshStats,
)

router = APIRouter(prefix="/api/viewer-3d", tags=["viewer-3d"])


@router.get("/formats", response_model=List[FormatCapability])
async def get_formats() -> List[FormatCapability]:
    """List supported 3D mesh formats and their capabilities."""
    return list_format_capabilities()


@router.post("/convert/plan", response_model=ConversionPlan)
async def create_conversion_plan(req: ConversionRequest) -> ConversionPlan:
    """Plan a 3D mesh format conversion and report any lossy warnings."""
    return plan_format_conversion(req)


@router.post("/lod/plan", response_model=LODPlanResult)
async def create_lod_plan(stats: MeshStats) -> LODPlanResult:
    """Generate a progressive LOD decimation chain for web 3D streaming."""
    return plan_lod_chain(stats)
