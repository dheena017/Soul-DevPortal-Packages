"""Public facade for workspace-ai-rigging."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    generate_blender_rig_script,
    get_humanoid_topology,
    get_skeleton_mappings,
    list_rig_presets,
    list_rigging_models,
    normalize_skeleton,
    retarget_skeleton,
    validate_skeleton,
)
from internal.models import (  # noqa: E402
    BlenderRigScriptRequest,
    BlenderRigScriptResult,
    BoneSegment,
    Joint3D,
    PoseType,
    RetargetRequest,
    RetargetResult,
    RiggingModelSpec,
    RigPreset,
    SkeletonFormat,
    SkeletonNormalizeRequest,
    SkeletonNormalizeResult,
    SkeletonValidationRequest,
    SkeletonValidationResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "BlenderRigScriptRequest",
    "BlenderRigScriptResult",
    "BoneSegment",
    "Joint3D",
    "PoseType",
    "RetargetRequest",
    "RetargetResult",
    "RigPreset",
    "RiggingModelSpec",
    "SkeletonFormat",
    "SkeletonNormalizeRequest",
    "SkeletonNormalizeResult",
    "SkeletonValidationRequest",
    "SkeletonValidationResult",
    "generate_blender_rig_script",
    "get_humanoid_topology",
    "get_skeleton_mappings",
    "list_rig_presets",
    "list_rigging_models",
    "normalize_skeleton",
    "retarget_skeleton",
    "router",
    "validate_skeleton",
]
