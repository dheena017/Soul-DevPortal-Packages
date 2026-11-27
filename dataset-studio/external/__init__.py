"""Public facade for workspace-dataset-studio."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    compute_dataset_stats,
    curate_and_split_dataset,
    get_health,
)
from internal.models import (  # noqa: E402
    DatasetHealthStatus,
    DatasetRecord,
    DatasetSplitConfig,
    DatasetStats,
    SplitRequest,
    SplitResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "DatasetHealthStatus",
    "DatasetRecord",
    "DatasetSplitConfig",
    "DatasetStats",
    "SplitRequest",
    "SplitResult",
    "compute_dataset_stats",
    "curate_and_split_dataset",
    "get_health",
    "router",
]
