# @workspace/node-pipelines — Cross-Modality Node Pipelines

> **Domain**: 9. Studio Workflow & Delivery · **Layer**: Layer 2 · **Python**: `workspace-node-pipelines`

Visual React Flow DAG editor with NetworkX topological runner.

## What Is `@workspace/node-pipelines` Used For?

- **Visual Media Graph Validation**: Validate `@xyflow/react` node-and-edge graphs for cycles, missing node references, and valid topological ordering before execution.
- **Staged Parallel Execution Planning**: Group independent DAG nodes into sequential execution stages (`ExecutionStage`) so downstream runners can execute each stage concurrently.
- **Cross-Modality AI Workflows**: Orchestrate multi-step pipelines combining transcription, video generation, captioning, and rendering nodes with deterministic dependency resolution.
- **Pre-Flight Pipeline Diagnostics**: Surface exact `cycle_nodes` and `missing_node_refs` in the UI so creators can fix broken wiring before submitting jobs.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@xyflow/react`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `networkx`, `huey`

## Python Exports (`external/__init__.py`)

- `ExecutionPlan`
- `ExecutionStage`
- `PipelineEdge`
- `PipelineGraph`
- `PipelineNode`
- `ValidationResult`
- `build_execution_plan`
- `router`
- `validate_and_sort_pipeline`

## FastAPI Routes (`/api/node-pipelines`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/node-pipelines/validate` | `ValidationResult` | Validate a visual node pipeline DAG and return topological order or cycle nodes. |
| `POST` | `/api/node-pipelines/plan` | `ExecutionPlan` | Build a staged parallel execution plan for a valid DAG. |

## TypeScript Exports (`@workspace/node-pipelines`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `validatePipeline`
- `buildExecutionPlan`

## Quick Start

```ts
import { getPackageMeta, validatePipeline, buildExecutionPlan } from '@workspace/node-pipelines';
```

```python
from node_pipelines.external import router, validate_and_sort_pipeline, build_execution_plan
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_node_pipelines.py` |
| **Demo Run** | `python Preview/run_node_pipelines.py --demo` |
| **JSON Demo** | `python Preview/run_node_pipelines.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
