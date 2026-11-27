"""Core OpenTelemetry-style metric and trace aggregation engine for telemetry."""

from collections import defaultdict
from typing import Dict, List
from .models import (
    MetricSample,
    MetricSummary,
    SpanRecord,
    TelemetryHealthStatus,
    TraceSummary,
)


def _percentile(sorted_vals: List[float], p: float) -> float:
    if not sorted_vals:
        return 0.0
    if len(sorted_vals) == 1:
        return round(sorted_vals[0], 4)
    rank = (p / 100.0) * (len(sorted_vals) - 1)
    lo = int(rank)
    hi = min(lo + 1, len(sorted_vals) - 1)
    frac = rank - lo
    return round(sorted_vals[lo] + frac * (sorted_vals[hi] - sorted_vals[lo]), 4)


def summarize_metrics(samples: List[MetricSample]) -> List[MetricSummary]:
    """Group metric samples by name and compute min, max, mean, p50, and p95."""
    grouped: Dict[str, List[float]] = defaultdict(list)
    for s in samples:
        grouped[s.name].append(s.value)

    summaries: List[MetricSummary] = []
    for name in sorted(grouped):
        vals = sorted(grouped[name])
        summaries.append(
            MetricSummary(
                name=name,
                count=len(vals),
                min_val=round(vals[0], 4),
                max_val=round(vals[-1], 4),
                mean_val=round(sum(vals) / len(vals), 4),
                p50_val=_percentile(vals, 50.0),
                p95_val=_percentile(vals, 95.0),
            )
        )
    return summaries


def summarize_traces(spans: List[SpanRecord]) -> List[TraceSummary]:
    """Aggregate spans by trace_id to compute wall-clock duration, errors, and root spans."""
    grouped: Dict[str, List[SpanRecord]] = defaultdict(list)
    for sp in spans:
        grouped[sp.trace_id].append(sp)

    summaries: List[TraceSummary] = []
    for tid in sorted(grouped):
        trace_spans = grouped[tid]
        min_start = min(s.start_ms for s in trace_spans)
        max_end = max(s.end_ms for s in trace_spans)
        error_count = sum(1 for s in trace_spans if s.status == "error")
        roots = [s.span_id for s in trace_spans if not s.parent_span_id]
        summaries.append(
            TraceSummary(
                trace_id=tid,
                span_count=len(trace_spans),
                total_duration_ms=max(0, max_end - min_start),
                error_count=error_count,
                root_spans=roots,
            )
        )
    return summaries


def get_health() -> TelemetryHealthStatus:
    """Return service health metadata for telemetry."""
    return TelemetryHealthStatus()
