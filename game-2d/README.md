# @workspace/game-2d — 2D Game Engine

> **Domain**: 11. Game Dev & Physics · **Layer**: Layer 2 · **Python**: `workspace-game-2d`

PixiJS/Phaser 2D canvas, tilemaps, and sprite-atlas packer.

## What Is @workspace/game-2d Used For?
- **Server-Authoritative 2D Physics Stepping**: Advance `AABBBody` entities with gravity, restitution, and world bounds (`step2DWorld`) via FastAPI for deterministic 2D simulation.
- **Pairwise AABB Collision Detection**: Query overlapping 2D hitboxes and penetration depths (`detectAabbCollisions`, `aabbIntersects`) for platformers, shooters, and UI physics toys.
- **2D Spatial Math & Vector Utilities**: Compute Euclidean distances (`vec2Distance`) and bounding-box intersections on the client without round-tripping to the server.
- **PixiJS / Phaser Scene Integration**: Combine client-side rendering in React 19 with backend simulation snapshots for replays, level editors, and multiplayer validation.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`pixi.js`, `phaser`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `pillow`)

## Python Exports (`game_2d.external`)
- **Router**: `router`
- **Functions / Classes**: `detect_aabb_collisions`, `get_health`, `step_2d_world`
- **Models / Enums**: `AABBBody`, `CollisionPair2D`, `Game2DHealthStatus`, `Step2DRequest`, `Step2DResult`, `Vec2`

## FastAPI Routes
- `GET /api/game-2d/health` -> `Game2DHealthStatus` — Report game-2d service status.
- `POST /api/game-2d/step` -> `Step2DResult` — Advance 2D physics world by one timestep.
- `POST /api/game-2d/collisions` -> `List[CollisionPair2D]` — Detect pairwise AABB collisions.

## TypeScript Exports (`@workspace/game-2d`)
- **Functions**: `getPackageMeta`, `aabbIntersects`, `vec2Distance`, `fetchGame2DHealth`, `step2DWorld`, `detectAabbCollisions`
- **Types**: `AABBBody`, `CollisionPair2D`, `Game2DHealthStatus`, `PackageMeta`, `Step2DRequest`, `Step2DResult`, `Vec2`

## Quick Start

```ts
import { getPackageMeta, aabbIntersects, vec2Distance } from '@workspace/game-2d';
```

```python
from game_2d.external import router, step_2d_world, detect_aabb_collisions
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_game_2d.py` |
| **Demo Run** | `python Preview/run_game_2d.py --demo` |
| **JSON Demo** | `python Preview/run_game_2d.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
