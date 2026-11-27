"""Public facade for workspace-data-charts."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import build_chart_plan, compute_nice_ticks, compute_series_stats  # noqa: E402
from internal.models import (  # noqa: E402
    AxisTick,
    ChartRenderPlan,
    ChartSeries,
    ChartSpec,
    ChartType,
    DataPoint,
    NormalizedPoint,
    NormalizedSeries,
    SeriesStats,
    TicksRequest,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AxisTick",
    "ChartRenderPlan",
    "ChartSeries",
    "ChartSpec",
    "ChartType",
    "DataPoint",
    "NormalizedPoint",
    "NormalizedSeries",
    "SeriesStats",
    "TicksRequest",
    "build_chart_plan",
    "compute_nice_ticks",
    "compute_series_stats",
    "router",
]
