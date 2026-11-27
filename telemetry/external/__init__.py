"""Public facade for workspace-telemetry."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    get_health,
    summarize_metrics,
    summarize_traces,
)
from internal.models import (  # noqa: E402
    MetricSample,
    MetricSummary,
    SpanRecord,
    SpanStatus,
    TelemetryHealthStatus,
    TraceSummary,
)
from external.routes import router  # noqa: E402

__all__ = [
    "MetricSample",
    "MetricSummary",
    "SpanRecord",
    "SpanStatus",
    "TelemetryHealthStatus",
    "TraceSummary",
    "get_health",
    "router",
    "summarize_metrics",
    "summarize_traces",
]
