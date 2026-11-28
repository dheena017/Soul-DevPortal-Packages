# @workspace/data-charts — Animated Data Visualization

> **Domain**: 8. Spatial, Interactive & Data Media · **Layer**: Layer 2 · **Python**: `workspace-data-charts`

D3, Recharts, Remotion frame charts, Manim, Plotly & Matplotlib.

## What Is `@workspace/data-charts` Used For?

- **Animated Motion-Graphics Charts**: Generate normalized chart render plans (`norm_x`, `norm_y`, `share_pct`) for Remotion or Manim video compositions without duplicating scaling math in the frontend.
- **Clean Axis Tick Generation**: Compute human-friendly, evenly spaced axis ticks (`computeNiceTicks`) for bar, line, area, and scatter plots across arbitrary numeric ranges.
- **Automated Data Storytelling & Callouts**: Calculate series descriptive statistics (min, max, mean, median, standard deviation) to drive automated insight captions and highlight keyframes.
- **Cross-Renderer Consistency**: Share one deterministic layout and stats contract across D3, Recharts, Plotly, and server-side Matplotlib exports.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `d3`, `recharts`, `remotion`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `manim`, `plotly`, `kaleido`, `matplotlib`

## Python Exports (`external/__init__.py`)

- `AxisTick`
- `ChartRenderPlan`
- `ChartSeries`
- `ChartSpec`
- `ChartType`
- `DataPoint`
- `NormalizedPoint`
- `NormalizedSeries`
- `SeriesStats`
- `TicksRequest`
- `build_chart_plan`
- `compute_nice_ticks`
- `compute_series_stats`
- `router`

## FastAPI Routes (`/api/data-charts`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/data-charts/ticks` | `List[AxisTick]` | Compute nice axis ticks for a numeric range. |
| `POST` | `/api/data-charts/stats` | `SeriesStats` | Compute descriptive statistics for a data series. |
| `POST` | `/api/data-charts/plan` | `ChartRenderPlan` | Generate a normalized chart render plan with ticks and statistics. |

## TypeScript Exports (`@workspace/data-charts`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `computeNiceTicks`
- `computeSeriesStats`
- `buildChartPlan`

## Quick Start

```ts
import { getPackageMeta, computeNiceTicks, computeSeriesStats, buildChartPlan } from '@workspace/data-charts';
```

```python
from data_charts.external import router, build_chart_plan, compute_nice_ticks, compute_series_stats
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_data_charts.py` |
| **Demo Run** | `python Preview/run_data_charts.py --demo` |
| **JSON Demo** | `python Preview/run_data_charts.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
