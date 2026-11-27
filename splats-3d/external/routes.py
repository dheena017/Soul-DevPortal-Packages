"""FastAPI public router for @workspace/splats-3d."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import analyze_splat_cloud, generate_orbit_path, parse_ply_header
from internal.models import (
    AnalyzeSplatsRequest,
    CameraOrbitRequest,
    CameraPose,
    PLYHeaderInfo,
    ParsePLYHeaderRequest,
    SplatSceneStats,
)

router = APIRouter(prefix="/api/splats-3d", tags=["splats-3d"])


@router.post("/parse-ply-header", response_model=PLYHeaderInfo)
async def parse_ply_header_endpoint(req: ParsePLYHeaderRequest) -> PLYHeaderInfo:
    """Parse a PLY header and inspect 3D Gaussian Splat attributes."""
    try:
        return parse_ply_header(req.header_text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/analyze", response_model=SplatSceneStats)
async def analyze_splats_endpoint(req: AnalyzeSplatsRequest) -> SplatSceneStats:
    """Compute bounding box, centroid, and attribute statistics for a splat cloud."""
    try:
        return analyze_splat_cloud(req.splats)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/camera-orbit", response_model=List[CameraPose])
async def camera_orbit_endpoint(req: CameraOrbitRequest) -> List[CameraPose]:
    """Generate an orbital camera trajectory around a 3D scene center."""
    return generate_orbit_path(req)
