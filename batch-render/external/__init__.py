"""Public facade for workspace-batch-render."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    BatchRenderStore,
    get_default_batch_store,
    get_health,
    list_render_presets,
    parse_csv_to_batch_request,
    plan_batch_render,
    register_render_preset,
)
from internal.models import (  # noqa: E402
    BatchJobRecord,
    BatchRenderHealthStatus,
    BatchRenderItem,
    BatchRenderJobRequest,
    BatchRenderPlan,
    CsvBatchRequest,
    RenderPreset,
    RenderTask,
    TaskStatusUpdateRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "BatchJobRecord",
    "BatchRenderHealthStatus",
    "BatchRenderItem",
    "BatchRenderJobRequest",
    "BatchRenderPlan",
    "BatchRenderStore",
    "CsvBatchRequest",
    "RenderPreset",
    "RenderTask",
    "TaskStatusUpdateRequest",
    "get_default_batch_store",
    "get_health",
    "list_render_presets",
    "parse_csv_to_batch_request",
    "plan_batch_render",
    "register_render_preset",
    "router",
]
