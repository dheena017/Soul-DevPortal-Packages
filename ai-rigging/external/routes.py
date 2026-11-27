"""FastAPI public router for @workspace/ai-rigging."""

from typing import Dict, List, Optional
from fastapi import APIRouter
from internal.engine import (
    generate_blender_rig_script,
    get_humanoid_topology,
    get_skeleton_mappings,
    list_rig_presets,
    list_rigging_models,
    normalize_skeleton,
    retarget_skeleton,
    validate_skeleton,
)
from internal.models import (
    BlenderRigScriptRequest,
    BlenderRigScriptResult,
    RetargetRequest,
    RetargetResult,
    RiggingModelSpec,
    RigPreset,
    SkeletonNormalizeRequest,
    SkeletonNormalizeResult,
    SkeletonValidationRequest,
    SkeletonValidationResult,
)

router = APIRouter(prefix="/api/ai-rigging", tags=["ai-rigging"])


@router.get("/models", response_model=List[RiggingModelSpec])
async def get_models() -> List[RiggingModelSpec]:
    """List registered auto-rigging and pose models."""
    return list_rigging_models()


@router.get("/topology")
async def get_topology() -> Dict[str, Optional[str]]:
    """Return canonical humanoid joint parent-child topology."""
    return get_humanoid_topology()


@router.get("/mappings")
async def get_mappings() -> Dict[str, Dict[str, str]]:
    """Return supported skeleton joint-name mappings (canonical, MediaPipe, VRM, Mixamo)."""
    return get_skeleton_mappings()


@router.get("/presets", response_model=List[RigPreset])
async def get_presets() -> List[RigPreset]:
    """List VRM 1.0 facial expression and Rive 2D IK rig presets."""
    return list_rig_presets()


@router.post("/validate-skeleton", response_model=SkeletonValidationResult)
async def validate_rig_skeleton(req: SkeletonValidationRequest) -> SkeletonValidationResult:
    """Validate 3D joint hierarchy, bone lengths, and bilateral symmetry."""
    return validate_skeleton(req)


@router.post("/retarget", response_model=RetargetResult)
async def retarget_rig_skeleton(req: RetargetRequest) -> RetargetResult:
    """Retarget joints between MediaPipe, VRM, Mixamo, and canonical humanoid formats."""
    return retarget_skeleton(req)


@router.post("/normalize", response_model=SkeletonNormalizeResult)
async def normalize_rig_skeleton(req: SkeletonNormalizeRequest) -> SkeletonNormalizeResult:
    """Center, ground, scale a skeleton to target height, and detect rest pose (T/A-pose)."""
    return normalize_skeleton(req)


@router.post("/blender-script", response_model=BlenderRigScriptResult)
async def create_blender_script(req: BlenderRigScriptRequest) -> BlenderRigScriptResult:
    """Generate a runnable Blender Python (bpy) armature & skinning script."""
    return generate_blender_rig_script(req)
