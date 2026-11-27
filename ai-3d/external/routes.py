"""FastAPI public router for @workspace/ai-3d."""

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query
from internal.engine import (
    Job3DStore,
    analyze_mesh_budget,
    enhance_3d_prompt,
    list_3d_models,
    plan_3d_generation,
    plan_lod_pipeline,
    recommend_3d_model,
)
from internal.models import (
    Generation3DPlan,
    Generation3DRequest,
    Job3DRecord,
    LODPipelinePlan,
    MeshBudgetReport,
    MeshStatsRequest,
    MeshTargetPlatform,
    Model3DSpec,
    Recommend3DRequest,
    Recommend3DResult,
)

router = APIRouter(prefix="/api/ai-3d", tags=["ai-3d"])
_DEFAULT_STORE = Job3DStore(":memory:")


@router.get("/models", response_model=List[Model3DSpec])
async def get_models(local_only: Optional[bool] = Query(default=None)) -> List[Model3DSpec]:
    """List registered local and cloud 3D generation models."""
    return list_3d_models(local_only=local_only)


@router.post("/recommend", response_model=Recommend3DResult)
async def recommend_model(req: Recommend3DRequest) -> Recommend3DResult:
    """Recommend the best local or cloud 3D model based on VRAM, PBR, and inputs."""
    return recommend_3d_model(req)


@router.get("/enhance-prompt")
async def enhance_prompt_endpoint(prompt: str, style: str = "realistic") -> dict:
    """Enhance a raw text prompt with 3D topology and PBR descriptors."""
    return {"prompt": prompt, "enhanced_prompt": enhance_3d_prompt(prompt, style=style)}


@router.post("/analyze-mesh", response_model=MeshBudgetReport)
async def analyze_mesh(req: MeshStatsRequest) -> MeshBudgetReport:
    """Analyze mesh polycount, texture VRAM, and platform budget compliance."""
    return analyze_mesh_budget(req)


@router.post("/validate-generation", response_model=Generation3DPlan)
async def validate_generation(req: Generation3DRequest) -> Generation3DPlan:
    """Validate a 3D generation request and estimate runtime/VRAM."""
    try:
        return plan_3d_generation(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/lod-plan", response_model=LODPipelinePlan)
async def get_lod_plan(
    source_faces: int = Query(gt=0),
    platform: MeshTargetPlatform = Query(default=MeshTargetPlatform.WEB),
) -> LODPipelinePlan:
    """Build a 3-tier LOD + Draco compression plan for web/mobile/desktop."""
    return plan_lod_pipeline(source_faces=source_faces, platform=platform)


@router.post("/jobs", response_model=Job3DRecord)
async def create_3d_job(req: Generation3DRequest) -> Job3DRecord:
    """Queue a new 3D mesh generation job in the SQLite WAL job store."""
    try:
        return _DEFAULT_STORE.create_job(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/jobs", response_model=List[Job3DRecord])
async def list_3d_jobs(limit: int = Query(default=25, ge=1, le=200)) -> List[Job3DRecord]:
    """List recent 3D mesh generation jobs."""
    return _DEFAULT_STORE.list_jobs(limit=limit)
