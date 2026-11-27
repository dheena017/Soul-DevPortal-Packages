"""Public facade for workspace-ai-3d."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    Job3DStore,
    analyze_mesh_budget,
    enhance_3d_prompt,
    list_3d_models,
    plan_3d_generation,
    plan_lod_pipeline,
    recommend_3d_model,
)
from internal.models import (  # noqa: E402
    Generation3DPlan,
    Generation3DRequest,
    Job3DRecord,
    Job3DStatus,
    LODLevelSpec,
    LODPipelinePlan,
    MeshBudgetReport,
    MeshFormat,
    MeshStatsRequest,
    MeshTargetPlatform,
    Model3DSpec,
    Recommend3DRequest,
    Recommend3DResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "Generation3DPlan",
    "Generation3DRequest",
    "Job3DRecord",
    "Job3DStatus",
    "Job3DStore",
    "LODLevelSpec",
    "LODPipelinePlan",
    "MeshBudgetReport",
    "MeshFormat",
    "MeshStatsRequest",
    "MeshTargetPlatform",
    "Model3DSpec",
    "Recommend3DRequest",
    "Recommend3DResult",
    "analyze_mesh_budget",
    "enhance_3d_prompt",
    "list_3d_models",
    "plan_3d_generation",
    "plan_lod_pipeline",
    "recommend_3d_model",
    "router",
]
