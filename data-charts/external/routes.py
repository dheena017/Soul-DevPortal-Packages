"""FastAPI public router for @workspace/data-charts."""

from typing import List
from fastapi import APIRouter
from internal.engine import build_chart_plan, compute_nice_ticks, compute_series_stats
from internal.models import (
    AxisTick,
    ChartRenderPlan,
    ChartSeries,
    ChartSpec,
    SeriesStats,
    TicksRequest,
)

router = APIRouter(prefix="/api/data-charts", tags=["data-charts"])


@router.post("/ticks", response_model=List[AxisTick])
async def ticks_endpoint(req: TicksRequest) -> List[AxisTick]:
    """Compute nice axis ticks for a numeric range."""
    return compute_nice_ticks(req.min_val, req.max_val, req.max_ticks)


@router.post("/stats", response_model=SeriesStats)
async def stats_endpoint(series: ChartSeries) -> SeriesStats:
    """Compute descriptive statistics for a data series."""
    return compute_series_stats(series)


@router.post("/plan", response_model=ChartRenderPlan)
async def plan_endpoint(spec: ChartSpec) -> ChartRenderPlan:
    """Generate a normalized chart render plan with ticks and statistics."""
    return build_chart_plan(spec)
