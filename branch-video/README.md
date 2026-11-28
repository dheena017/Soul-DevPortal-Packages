# @workspace/branch-video — Interactive Branching Video

> **Domain**: 8. Spatial, Interactive & Data Media · **Layer**: Layer 2 · **Python**: `workspace-branch-video`

React Flow branch builder, HTML5 video overlay, and SQLite analytics.

## What Is `@workspace/branch-video` Used For?

- **Interactive Choose-Your-Own-Adventure Films**: Model multi-ending video narratives with choice overlays, conditional state flags, and deterministic playback transitions.
- **Interactive Product Demos & Onboarding**: Guide users through personalized feature walkthroughs where each video clip branches based on role or selection.
- **Compliance & Scenario Training**: Author branching training simulations and verify there are no dead-end clips, broken target IDs, or unreachable scenes before publishing.
- **Narrative QA & Path Coverage**: Enumerate all acyclic paths from the start node to terminal endings to audit every storyline and test branch coverage.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@xyflow/react`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiosqlite`

## Python Exports (`external/__init__.py`)

- `AdvanceRequest`
- `BranchGraph`
- `BranchValidationReport`
- `ChoiceOption`
- `PlaybackState`
- `VideoNode`
- `advance_playback`
- `find_paths_to_endings`
- `router`
- `validate_branch_graph`

## FastAPI Routes (`/api/branch-video`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/branch-video/validate` | `BranchValidationReport` | Validate a branching video narrative graph. |
| `POST` | `/api/branch-video/advance` | `PlaybackState` | Advance interactive playback state given a choice. |
| `POST` | `/api/branch-video/paths` | `List[List[str]]` | Find all acyclic paths from start to terminal ending nodes. |

## TypeScript Exports (`@workspace/branch-video`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `validateBranchGraph`
- `advancePlayback`
- `findPathsToEndings`

## Quick Start

```ts
import { getPackageMeta, validateBranchGraph, advancePlayback, findPathsToEndings } from '@workspace/branch-video';
```

```python
from branch_video.external import router, validate_branch_graph, advance_playback, find_paths_to_endings
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_branch_video.py` |
| **Demo Run** | `python Preview/run_branch_video.py --demo` |
| **JSON Demo** | `python Preview/run_branch_video.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
