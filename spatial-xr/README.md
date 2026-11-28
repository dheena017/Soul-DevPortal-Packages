# @workspace/spatial-xr — AR / VR & Spatial Video

> **Domain**: 8. Spatial, Interactive & Data Media · **Layer**: Layer 2 · **Python**: `workspace-spatial-xr`

React Three XR, equirectangular v360 projection, and USDZ export.

## What Is `@workspace/spatial-xr` Used For?

- **WebXR & Spatial Pose Math**: Convert between human-readable ZYX Euler angles (degrees) and unit quaternions for 6DoF headset, controller, and 3D object orientation tracking.
- **AR Surface Hit-Testing & Placement**: Perform deterministic 3D ray-plane intersection tests to snap virtual annotations, props, or UI panels onto floors, walls, and tabletops.
- **3D-to-2D HUD Overlay Projection**: Project 3D world coordinates into normalized device coordinates (NDC) and viewport pixel positions to anchor 2D labels, callouts, and hotspots over WebXR scenes.
- **Spatial Video & USDZ Scene Calibration**: Validate camera intrinsics, field of view, and object transforms before exporting spatial scenes to Apple Vision Pro / USDZ or `@react-three/xr`.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@react-three/xr`, `three`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `usd-core`

## Python Exports (`external/__init__.py`)

- `EulerAnglesDeg`
- `HitTestRay`
- `HitTestResult`
- `PlaneTarget`
- `Pose6DoF`
- `ProjectPointRequest`
- `ProjectionResult`
- `Quaternion`
- `Vec3`
- `euler_to_quaternion`
- `normalize_quaternion`
- `project_point_to_viewport`
- `quaternion_to_euler`
- `raycast_plane`
- `router`

## FastAPI Routes (`/api/spatial-xr`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/spatial-xr/convert/euler-to-quat` | `Quaternion` | Convert ZYX Euler angles (degrees) to a unit quaternion. |
| `POST` | `/api/spatial-xr/convert/quat-to-euler` | `EulerAnglesDeg` | Convert a quaternion to ZYX Euler angles (degrees). |
| `POST` | `/api/spatial-xr/raycast` | `HitTestResult` | Perform a 3D ray-plane intersection test. |
| `POST` | `/api/spatial-xr/project` | `ProjectionResult` | Project a 3D world point to 2D viewport pixel coordinates. |

## TypeScript Exports (`@workspace/spatial-xr`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `eulerToQuaternion`
- `quaternionToEuler`
- `raycastPlane`
- `projectPoint`

## Quick Start

```ts
import { getPackageMeta, eulerToQuaternion, quaternionToEuler, raycastPlane, projectPoint } from '@workspace/spatial-xr';
```

```python
from spatial_xr.external import router, euler_to_quaternion, quaternion_to_euler, raycast_plane, project_point_to_viewport
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_spatial_xr.py` |
| **Demo Run** | `python Preview/run_spatial_xr.py --demo` |
| **JSON Demo** | `python Preview/run_spatial_xr.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
