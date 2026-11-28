# @workspace/render-queue — Distributed Render Queue

> **Domain**: 9. Studio Workflow & Delivery · **Layer**: Layer 2 · **Python**: `workspace-render-queue`

SSE-monitored Huey/tinyjobs render queue backed by SQLite WAL.

## What Is `@workspace/render-queue` Used For?

- **Priority Video Export Scheduling**: Enqueue render jobs with configurable priority (`1–10`), output presets, and retry budgets backed by SQLite WAL.
- **Worker Claim & State Machine**: Let distributed render workers atomically claim the highest-priority queued job and transition it through `running`, `completed`, `failed`, or `cancelled`.
- **Automatic Retry Handling**: Re-queue failed jobs automatically when `attempts < max_retries` while recording `last_error` diagnostics for observability.
- **Studio Render Dashboard**: Monitor active, queued, and completed exports in `@tanstack/react-query` UIs and cancel stale jobs on demand.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@tanstack/react-query`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiosqlite`, `huey`, `tinyjobs`

## Python Exports (`external/__init__.py`)

- `JobCompleteRequest`
- `JobFailRequest`
- `JobStatus`
- `RenderJob`
- `RenderJobCreate`
- `RenderQueueStore`
- `router`

## FastAPI Routes (`/api/render-queue`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/render-queue/jobs` | `RenderJob (201)` | Enqueue a new render job. |
| `GET` | `/api/render-queue/jobs` | `List[RenderJob]` | List render jobs ordered by priority (optional status filter). |
| `POST` | `/api/render-queue/jobs/claim` | `Optional[RenderJob]` | Claim the next highest-priority queued render job. |
| `POST` | `/api/render-queue/jobs/{job_id}/complete` | `RenderJob` | Mark a running job as completed. |
| `POST` | `/api/render-queue/jobs/{job_id}/fail` | `RenderJob` | Report a job failure (re-queues if retries remain, else marks failed). |
| `POST` | `/api/render-queue/jobs/{job_id}/cancel` | `RenderJob` | Cancel a queued or running job. |

## TypeScript Exports (`@workspace/render-queue`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `enqueueRenderJob`
- `listRenderJobs`
- `claimNextRenderJob`
- `completeRenderJob`
- `failRenderJob`
- `cancelRenderJob`

## Quick Start

```ts
import {
  getPackageMeta,
  enqueueRenderJob,
  listRenderJobs,
  claimNextRenderJob,
  completeRenderJob,
  failRenderJob,
  cancelRenderJob,
} from '@workspace/render-queue';
```

```python
from render_queue.external import router, RenderQueueStore, RenderJobCreate, JobStatus
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_render_queue.py` |
| **Demo Run** | `python Preview/run_render_queue.py --demo` |
| **JSON Demo** | `python Preview/run_render_queue.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
