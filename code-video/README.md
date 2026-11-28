# @workspace/code-video — Code-to-Video & Explainers

> **Domain**: 8. Spatial, Interactive & Data Media · **Layer**: Layer 2 · **Python**: `workspace-code-video`

Shiki Magic Move, Remotion, Manim, Pygments & Playwright capture.

## What Is `@workspace/code-video` Used For?

- **Automated Code Walkthrough Videos**: Turn multi-step code refactors or tutorials into timed typing animations and highlight timelines for Remotion or Shiki Magic Move.
- **Line-Level Diff Storytelling**: Compute structured `keep` / `insert` / `delete` line diffs between before/after snippets so video frames emphasize only what changed.
- **Developer Changelog & Release Reels**: Convert PR diffs and API migration examples into reproducible, frame-timed explainer sequences.
- **Interactive Coding Courseware**: Synchronize slide hold durations, typing speeds (`chars_per_sec`), and line-highlight cues across programming lessons.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `shiki`, `shiki-magic-move`, `remotion`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `manim`, `pygments`, `playwright`

## Python Exports (`external/__init__.py`)

- `CodeDiffRequest`
- `CodeDiffResult`
- `CodeLineDiff`
- `CodeSlideSpec`
- `CodeTimeline`
- `CodeTimelineRequest`
- `DiffOp`
- `TypingStep`
- `build_code_timeline`
- `compute_code_diff`
- `router`

## FastAPI Routes (`/api/code-video`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/code-video/diff` | `CodeDiffResult` | Compute a line-level syntax diff between two code versions. |
| `POST` | `/api/code-video/timeline` | `CodeTimeline` | Build a typing animation and highlight timeline across code slides. |

## TypeScript Exports (`@workspace/code-video`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `computeCodeDiff`
- `buildCodeTimeline`

## Quick Start

```ts
import { getPackageMeta, computeCodeDiff, buildCodeTimeline } from '@workspace/code-video';
```

```python
from code_video.external import router, compute_code_diff, build_code_timeline
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_code_video.py` |
| **Demo Run** | `python Preview/run_code_video.py --demo` |
| **JSON Demo** | `python Preview/run_code_video.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
