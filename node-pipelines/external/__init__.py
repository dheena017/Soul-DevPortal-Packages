"""Public facade for workspace-node-pipelines."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import build_execution_plan, validate_and_sort_pipeline  # noqa: E402
from internal.models import (  # noqa: E402
    ExecutionPlan,
    ExecutionStage,
    PipelineEdge,
    PipelineGraph,
    PipelineNode,
    ValidationResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "ExecutionPlan",
    "ExecutionStage",
    "PipelineEdge",
    "PipelineGraph",
    "PipelineNode",
    "ValidationResult",
    "build_execution_plan",
    "router",
    "validate_and_sort_pipeline",
]
