"""Isolated internal unit tests for telemetry."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import summarize_metrics, summarize_traces
from internal.models import MetricSample, SpanRecord


def test_metric_and_trace_summaries() -> None:
    metrics = summarize_metrics(
        [
            MetricSample(name="http.duration_ms", value=10.0),
            MetricSample(name="http.duration_ms", value=20.0),
            MetricSample(name="http.duration_ms", value=30.0),
            MetricSample(name="http.duration_ms", value=100.0),
        ]
    )
    assert len(metrics) == 1
    m = metrics[0]
    assert m.count == 4
    assert m.min_val == 10.0
    assert m.max_val == 100.0
    assert m.mean_val == 40.0
    assert m.p50_val == 25.0

    traces = summarize_traces(
        [
            SpanRecord(trace_id="t1", span_id="s1", name="GET /", start_ms=100, end_ms=250, status="ok"),
            SpanRecord(
                trace_id="t1",
                span_id="s2",
                parent_span_id="s1",
                name="db.query",
                start_ms=120,
                end_ms=210,
                status="error",
            ),
        ]
    )
    assert len(traces) == 1
    t = traces[0]
    assert t.span_count == 2
    assert t.total_duration_ms == 150
    assert t.error_count == 1
    assert t.root_spans == ["s1"]


if __name__ == "__main__":
    test_metric_and_trace_summaries()
    print("OK internal: telemetry")
