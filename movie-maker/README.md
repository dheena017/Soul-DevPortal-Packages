# @workspace/movie-maker — Movie Creating

> **Domain**: 1. Video & Film · **Layer**: Layer 2 · **Python**: `workspace-movie-maker`

Programmatic movie & scene composition.

## What Is @workspace/movie-maker Used For?

- **Multi-Scene Storyboard Authoring**: Define structured storyboards with video, image, text, audio, and shape layers plus crossfade, wipe, and dip-to-black transitions.
- **Frame-Accurate Render Planning**: Compile validated storyboards into exact scene frame offsets (`start_frame`, `end_frame`) and FFmpeg filter scripts.
- **Resolution Preset Management**: Standardize output dimensions across 1080p, 4K, vertical Reels/Shorts, and square social formats.
- **Remotion & MoviePy Integration**: Share a single typed storyboard schema between React Remotion previews and Python backend rendering.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `remotion`, `@remotion/player`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `movis`, `moviepy`, `manim`

## Python Exports (`movie_maker.external`)

- `RESOLUTION_PRESETS`
- `RenderPlan`
- `Resolution`
- `SceneLayer`
- `SceneOffset`
- `SceneSpec`
- `SceneTransition`
- `Storyboard`
- `StoryboardValidation`
- `compile_render_plan`
- `router`
- `validate_storyboard`

## FastAPI Routes

- `GET /api/movie-maker/presets` -> `Dict[str, Resolution]` — Return standard video resolution presets.
- `POST /api/movie-maker/validate` -> `StoryboardValidation` — Validate a storyboard's scenes, layers, and transitions.
- `POST /api/movie-maker/compile-plan` -> `RenderPlan` — Compile a validated storyboard into a frame-accurate render plan.

## TypeScript Exports (`@workspace/movie-maker`)

**Functions:**
- `getPackageMeta()`
- `estimateTotalDurationSec(board)`
- `fetchResolutionPresets(baseUrl?)`
- `validateStoryboard(board, baseUrl?)`
- `compileRenderPlan(board, baseUrl?)`

**Types:**
- `PackageMeta`
- `Resolution`
- `TransitionKind`
- `SceneTransition`
- `LayerKind`
- `SceneLayer`
- `SceneSpec`
- `Storyboard`
- `SceneOffset`
- `StoryboardValidation`
- `RenderPlan`

## Quick Start

```ts
import { getPackageMeta, estimateTotalDurationSec } from '@workspace/movie-maker';
```

```python
from movie_maker.external import router, compile_render_plan, validate_storyboard, RESOLUTION_PRESETS
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_movie_maker.py` |
| **Demo Run** | `python Preview/run_movie_maker.py --demo` |
| **JSON Demo** | `python Preview/run_movie_maker.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
