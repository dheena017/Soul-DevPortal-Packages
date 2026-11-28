# @workspace/ui-studio — UI Component Studio

> **Domain**: 10. Design Systems & UI · **Layer**: Layer 2 · **Python**: `workspace-ui-studio`

Radix primitives, CVA, tailwind-merge, and live prop registry.

## What Is @workspace/ui-studio Used For?
- **Visual Canvas Grid Snapping**: Snap `CanvasElement` frames, buttons, and text blocks to configurable pixel grids (`snapElements`, `snapValue`) for clean layout alignment.
- **Collision & Overlap Detection**: Detect overlapping canvas elements and compute their union `BoundingBox` (`detectOverlaps`) to warn designers of unintended element stacking.
- **Multi-Element Alignment**: Align selected canvas items along `left`, `center`, `right`, or `top` axes (`alignElements`) in a visual UI builder.
- **Component Playground & Prop Registry**: Pair Radix UI primitives and CVA variants with aspect-ratio helpers (`computeAspectRatio`) and FastAPI layout geometry endpoints.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`@radix-ui/react-dialog`, `class-variance-authority`, `tailwind-merge`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`)

## Python Exports (`ui_studio.external`)
- **Router**: `router`
- **Functions / Classes**: `align_elements`, `compute_bounding_box`, `detect_overlaps`, `get_health`, `snap_elements_to_grid`
- **Models / Enums**: `AlignMode`, `AlignRequest`, `BoundingBox`, `CanvasElement`, `ElementKind`, `OverlapReport`, `SnapRequest`, `StudioHealthStatus`

## FastAPI Routes
- `GET /api/ui-studio/health` -> `StudioHealthStatus` — Report ui-studio service status.
- `POST /api/ui-studio/snap` -> `List[CanvasElement]` — Snap canvas elements to a grid.
- `POST /api/ui-studio/overlaps` -> `OverlapReport` — Detect overlapping elements and compute union bounding box.
- `POST /api/ui-studio/align` -> `List[CanvasElement]` — Align canvas elements according to the requested alignment mode.

## TypeScript Exports (`@workspace/ui-studio`)
- **Functions**: `getPackageMeta`, `snapValue`, `computeAspectRatio`, `fetchStudioHealth`, `snapElements`, `detectOverlaps`, `alignElements`
- **Types**: `AlignMode`, `AlignRequest`, `BoundingBox`, `CanvasElement`, `ElementKind`, `OverlapReport`, `PackageMeta`, `SnapRequest`, `StudioHealthStatus`

## Quick Start

```ts
import { getPackageMeta, snapValue, computeAspectRatio } from '@workspace/ui-studio';
```

```python
from ui_studio.external import router, snap_elements_to_grid, detect_overlaps, align_elements
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ui_studio.py` |
| **Demo Run** | `python Preview/run_ui_studio.py --demo` |
| **JSON Demo** | `python Preview/run_ui_studio.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
