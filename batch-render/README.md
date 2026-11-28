# @workspace/batch-render — Template & Batch Rendering

> **Domain**: 7. Brand, Marketing & E-Commerce · **Layer**: Layer 2 · **Python**: `workspace-batch-render`

CSV-driven Remotion & FFmpeg batch rendering with deduplication and a SQLite WAL job queue.

## What Is @workspace/batch-render Used For?
`@workspace/batch-render` automates high-volume, multi-format media rendering pipelines:
1. **CSV-Driven Creative Variations**: Parses spreadsheet rows into parameterized Remotion compositions and FFmpeg render jobs (e.g., localized ad creatives or personalized video variants).
2. **Matrix Expansion & Deduplication**: Expands `items × presets` into deduplicated tasks with wall-clock time estimates before queueing.
3. **Persistent SQLite WAL Job Queue**: Tracks per-task progress, supports cancellation and failed-task retries, and persists job state across restarts.
4. **Custom Output Presets**: Manages reusable resolution, FPS, bitrate, and codec presets for social, web, and broadcast targets.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `remotion`, `@remotion/player`, `papaparse`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `pandas`, `polars`, `huey`

## Python Exports (`external/__init__.py`)

- **Functions / Classes / Router**: `BatchRenderStore`, `get_default_batch_store`, `get_health`, `list_render_presets`, `parse_csv_to_batch_request`, `plan_batch_render`, `register_render_preset`, `router`
- **Models / Types**: `BatchJobRecord`, `BatchRenderHealthStatus`, `BatchRenderItem`, `BatchRenderJobRequest`, `BatchRenderPlan`, `CsvBatchRequest`, `RenderPreset`, `RenderTask`, `TaskStatusUpdateRequest`

```python
from batch_render.external import (
    BatchRenderStore,
    list_render_presets,
    parse_csv_to_batch_request,
    plan_batch_render,
    router,
)
```

## FastAPI Routes (`/api/batch-render`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/batch-render/health` | Report service health and SQLite WAL storage status. |
| `GET` | `/api/batch-render/presets` | List configured render output presets. |
| `POST` | `/api/batch-render/presets` | Register or update a custom render output preset. |
| `POST` | `/api/batch-render/parse-csv` | Parse CSV rows into a `BatchRenderJobRequest`. |
| `POST` | `/api/batch-render/plan` | Expand items x presets into deduplicated FFmpeg/Remotion tasks. |
| `POST` | `/api/batch-render/jobs` | Enqueue a batch render job in SQLite WAL. |
| `POST` | `/api/batch-render/jobs/from-csv` | Parse CSV text and enqueue a batch render job. |
| `GET` | `/api/batch-render/jobs` | List queued and completed batch render jobs. |
| `GET` | `/api/batch-render/jobs/{job_id}` | Get a batch render job and all its tasks. |
| `PATCH` | `/api/batch-render/jobs/{job_id}/tasks/{task_id}` | Update task status and recompute job progress. |
| `POST` | `/api/batch-render/jobs/{job_id}/cancel` | Cancel all pending tasks in a job. |
| `POST` | `/api/batch-render/jobs/{job_id}/retry` | Re-queue failed tasks back to pending. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `cancelBatchJob`, `createBatchRenderClient`, `enqueueBatchJob`, `enqueueBatchJobFromCsv`, `formatDuration`, `getBatchJob`, `getBatchRenderHealth`, `getPackageMeta`, `listBatchJobs`, `listRenderPresets`, `parseBatchCsv`, `planBatchRender`, `registerRenderPreset`, `retryBatchJob`, `updateBatchTaskStatus`
- **Types**: `BatchJobRecord`, `BatchRenderHealthStatus`, `BatchRenderItem`, `BatchRenderJobRequest`, `BatchRenderPlan`, `CsvBatchRequest`, `PackageMeta`, `RenderPreset`, `RenderTask`, `TaskStatus`, `TaskStatusUpdateRequest`

```ts
import { createBatchRenderClient, formatDuration, listRenderPresets, planBatchRender } from '@workspace/batch-render';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_batch_render.py` |
| **Demo Run** | `python Preview/run_batch_render.py --demo` |
| **JSON Demo** | `python Preview/run_batch_render.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
