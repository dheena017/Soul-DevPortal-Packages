# @workspace/physics-3d — 3D Physics Simulation

> **Domain**: 11. Game Dev & Physics · **Layer**: Layer 2 · **Python**: `workspace-physics-3d`

Rapier/Cannon-es browser physics and PyBullet/Trimesh collision baking.

## What Is @workspace/physics-3d Used For?
- **3D Rigid-Body Simulation**: Step `RigidBody3D` sphere scenes with gravity, ground-plane bounce, and contact detection (`simulate3DStep`) while tracking total kinetic energy.
- **3D Raycasting & Hit Testing**: Cast `Ray3D` probes against 3D scenes (`raycastSpheres`) to compute exact hit distances and surface intersection points for picking or line-of-sight checks.
- **3D Vector Math Helpers**: Compute vector magnitudes (`vec3Length`) and unit directions (`vec3Normalize`) directly in TypeScript for Three.js / Rapier integrations.
- **Client-Server Physics Sync**: Pair React Three Fiber / Cannon-es client rendering with deterministic FastAPI physics validation endpoints.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`@react-three/rapier`, `cannon-es`, `three`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `pybullet`, `trimesh`)

## Python Exports (`physics_3d.external`)
- **Router**: `router`
- **Functions / Classes**: `get_health`, `raycast_spheres`, `simulate_3d_step`
- **Models / Enums**: `Physics3DHealthStatus`, `Ray3D`, `RayHit`, `RaycastRequest`, `RigidBody3D`, `Sim3DRequest`, `Sim3DResult`, `Vec3`

## FastAPI Routes
- `GET /api/physics-3d/health` -> `Physics3DHealthStatus` — Report physics-3d service status.
- `POST /api/physics-3d/simulate` -> `Sim3DResult` — Advance 3D rigid-body sphere simulation by one step.
- `POST /api/physics-3d/raycast` -> `Optional[RayHit]` — Cast a 3D ray against a scene of rigid spheres.

## TypeScript Exports (`@workspace/physics-3d`)
- **Functions**: `getPackageMeta`, `vec3Length`, `vec3Normalize`, `fetchPhysics3DHealth`, `simulate3DStep`, `raycastSpheres`
- **Types**: `PackageMeta`, `Physics3DHealthStatus`, `Ray3D`, `RayHit`, `RaycastRequest`, `RigidBody3D`, `Sim3DRequest`, `Sim3DResult`, `Vec3`

## Quick Start

```ts
import { getPackageMeta, vec3Length, vec3Normalize } from '@workspace/physics-3d';
```

```python
from physics_3d.external import router, simulate_3d_step, raycast_spheres
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_physics_3d.py` |
| **Demo Run** | `python Preview/run_physics_3d.py --demo` |
| **JSON Demo** | `python Preview/run_physics_3d.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
