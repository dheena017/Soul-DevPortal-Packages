# @workspace/telemetry — Studio Telemetry & Health

> **Domain**: 13. Testing, Evals & Telemetry · **Layer**: Layer 2 · **Python**: `workspace-telemetry`

Web Vitals, ErrorBoundary, psutil CPU/GPU VRAM & SSE health.

## What Is @workspace/telemetry Used For?
- **Metric Percentile Aggregation**: Send raw `MetricSample` batches (Web Vitals, latencies, GPU VRAM) to `/api/telemetry/metrics/summarize` (`summarizeMetrics`) to compute `min`, `max`, `mean`, `p50`, and `p95` summaries.
- **Distributed Trace Summarization**: Aggregate OTLP-compatible `SpanRecord` spans by `trace_id` (`summarizeTraces`) to inspect total duration, error counts, and root spans.
- **Client-Side Span Inspection**: Compute individual span durations (`computeSpanDurationMs`) and filter failing spans (`isErrorSpan`) in React 19 telemetry dashboards.
- **Service & System Health Monitoring**: Poll `/api/telemetry/health` (`fetchTelemetryHealth`) alongside `psutil` CPU/GPU VRAM and SSE health streams.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `psutil`)

## Python Exports (`telemetry.external`)
- **Router**: `router`
- **Functions / Classes**: `get_health`, `summarize_metrics`, `summarize_traces`
- **Models / Enums**: `MetricSample`, `MetricSummary`, `SpanRecord`, `SpanStatus`, `TelemetryHealthStatus`, `TraceSummary`

## FastAPI Routes
- `GET /api/telemetry/health` -> `TelemetryHealthStatus` — Report telemetry service status.
- `POST /api/telemetry/metrics/summarize` -> `List[MetricSummary]` — Summarize metric samples by name with min/max/mean/p50/p95.
- `POST /api/telemetry/traces/summarize` -> `List[TraceSummary]` — Summarize distributed trace spans by `trace_id`.

## TypeScript Exports (`@workspace/telemetry`)
- **Functions**: `getPackageMeta`, `computeSpanDurationMs`, `isErrorSpan`, `fetchTelemetryHealth`, `summarizeMetrics`, `summarizeTraces`
- **Types**: `MetricSample`, `MetricSummary`, `PackageMeta`, `SpanRecord`, `SpanStatus`, `TelemetryHealthStatus`, `TraceSummary`

## Quick Start

```ts
import { getPackageMeta, computeSpanDurationMs, isErrorSpan } from '@workspace/telemetry';
```

```python
from telemetry.external import router, summarize_metrics, summarize_traces
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_telemetry.py` |
| **Demo Run** | `python Preview/run_telemetry.py --demo` |
| **JSON Demo** | `python Preview/run_telemetry.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
