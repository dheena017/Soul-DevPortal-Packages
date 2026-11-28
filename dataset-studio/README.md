# @workspace/dataset-studio — Synthetic Dataset Studio

> **Domain**: 13. Testing, Evals & Telemetry · **Layer**: Layer 2 · **Python**: `workspace-dataset-studio`

Dataset curation grid with Faker/LLM generation & JSONL/Parquet export.

## What Is @workspace/dataset-studio Used For?
- **Dataset Quality Profiling**: Inspect `DatasetRecord` collections for duplicate entries, empty text rows, average character length, and label distribution (`computeDatasetStats`).
- **Deterministic Train/Val/Test Splitting**: Deduplicate, filter empty rows, and split datasets reproducibly by seed (`splitDataset`, `validateSplitRatios`).
- **LLM Token Budget Estimation**: Estimate token counts per row (`estimateTokenCount`) inside `@tanstack/react-table` curation grids before fine-tuning or eval runs.
- **Synthetic Data Curation Pipelines**: Combine Faker/LLM data generation on the FastAPI backend with interactive browser review and export.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`@tanstack/react-table`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `datasets`, `faker`, `pillow`, `pydantic-ai`)

## Python Exports (`dataset_studio.external`)
- **Router**: `router`
- **Functions / Classes**: `compute_dataset_stats`, `curate_and_split_dataset`, `get_health`
- **Models / Enums**: `DatasetHealthStatus`, `DatasetRecord`, `DatasetSplitConfig`, `DatasetStats`, `SplitRequest`, `SplitResult`

## FastAPI Routes
- `GET /api/dataset-studio/health` -> `DatasetHealthStatus` — Report dataset-studio service status.
- `POST /api/dataset-studio/stats` -> `DatasetStats` — Profile dataset records for duplicates, empty text, and label distribution.
- `POST /api/dataset-studio/split` -> `SplitResult` — Deduplicate and deterministically split dataset into train/val/test.

## TypeScript Exports (`@workspace/dataset-studio`)
- **Functions**: `getPackageMeta`, `validateSplitRatios`, `estimateTokenCount`, `fetchDatasetHealth`, `computeDatasetStats`, `splitDataset`
- **Types**: `DatasetHealthStatus`, `DatasetRecord`, `DatasetSplitConfig`, `DatasetStats`, `PackageMeta`, `SplitRequest`, `SplitResult`

## Quick Start

```ts
import { getPackageMeta, validateSplitRatios, estimateTokenCount } from '@workspace/dataset-studio';
```

```python
from dataset_studio.external import router, compute_dataset_stats, curate_and_split_dataset
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_dataset_studio.py` |
| **Demo Run** | `python Preview/run_dataset_studio.py --demo` |
| **JSON Demo** | `python Preview/run_dataset_studio.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
