# `@workspace/scene-3d` (3D Scene Creating & Modeling)

> **Domain**: 4. 3D & Spatial · **Layer**: Layer 2 · **Python**: `workspace-scene-3d`

React Three Fiber scenes, Blender Python, Trimesh, and CadQuery.

## What Is @workspace/scene-3d Used For?
`@workspace/scene-3d` handles 3D spatial math, transform hierarchies, and scene bounding calculations:
1. **Euler-to-Quaternion Conversion**: Converts XYZ Euler angles in degrees into normalized unit quaternions for rotation interpolation and export.
2. **4x4 TRS Matrix Composition**: Builds 4x4 translation-rotation-scale transformation matrices from `Transform3D` inputs.
3. **Scene Graph World Bounds**: Evaluates parent-child `SceneNode` hierarchies to compute world-space axis-aligned bounding boxes (AABB) and tree depth.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `three`, `@react-three/fiber`, `@react-three/drei`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `bpy`, `trimesh`, `cadquery`

## Python Exports (`external`)

```python
from external import (
    BoundingBox3D,
    Quaternion,
    SceneGraphSummary,
    SceneNode,
    TRSMatrixResult,
    Transform3D,
    Vec3,
    compose_trs_matrix,
    compute_world_bounds,
    euler_to_quaternion,
    router,
)
```

## FastAPI Routes (`/api/scene-3d`)

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/scene-3d/math/euler-to-quat` | Convert XYZ Euler angles in degrees to a unit quaternion (`Quaternion`) |
| `POST` | `/api/scene-3d/math/trs-matrix` | Compose a 4x4 TRS matrix and quaternion from a 3D transform (`TRSMatrixResult`) |
| `POST` | `/api/scene-3d/scene/bounds` | Evaluate parent-child hierarchy transforms and return world AABB bounds (`SceneGraphSummary`) |

## TypeScript Exports (`@workspace/scene-3d`)

```ts
import {
  getPackageMeta,
  createScene3dClient,
} from '@workspace/scene-3d';
```

- **Functions**: `getPackageMeta()`, `createScene3dClient(baseUrl?)`
- **Types**: `Vec3`, `Quaternion`, `Transform3D`, `SceneNode`, `TRSMatrixResult`, `BoundingBox3D`, `SceneGraphSummary`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_scene_3d.py` |
| **Demo Run** | `python Preview/run_scene_3d.py --demo` |
| **JSON Demo** | `python Preview/run_scene_3d.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
