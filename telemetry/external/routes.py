"""FastAPI public router for @workspace/telemetry."""

from typing import List
from fastapi import APIRouter
from internal.engine import get_health, summarize_metrics, summarize_traces
from internal.models import (
    MetricSample,
    MetricSummary,
    SpanRecord,
    TelemetryHealthStatus,
    TraceSummary,
)

router = APIRouter(prefix="/api/telemetry", tags=["telemetry"])


@router.get("/health", response_model=TelemetryHealthStatus)
async def health_check() -> TelemetryHealthStatus:
    """Report telemetry service status."""
    return get_health()


@router.post("/metrics/summarize", response_model=List[MetricSummary])
async def summarize_metrics_endpoint(samples: List[MetricSample]) -> List[MetricSummary]:
    """Summarize metric samples by name with min/max/mean/p50/p95."""
    return summarize_metrics(samples)


@router.post("/traces/summarize", response_model=List[TraceSummary])
async def summarize_traces_endpoint(spans: List[SpanRecord]) -> List[TraceSummary]:
    """Summarize distributed trace spans by trace_id."""
    return summarize_traces(spans)
