# @workspace/splats-3d — 3D Gaussian Splatting

> **Domain**: 8. Spatial, Interactive & Data Media · **Layer**: Layer 2 · **Python**: `workspace-splats-3d`

Gaussian splat viewer and Nerfstudio/gsplat/PyCOLMAP reconstruction.

## What Is `@workspace/splats-3d` Used For?

- **Photogrammetry & NeRF Asset Inspection**: Parse `.ply` headers from Nerfstudio or gsplat exports to verify spherical-harmonics degree, vertex counts, and Gaussian attribute completeness before loading scenes in the browser.
- **3D Scene Framing & Auto-Centering**: Compute bounding boxes, centroids, and mean opacity/scale statistics for splat clouds to automatically frame products, real-estate scans, or studio sets.
- **Turntable & Flythrough Camera Paths**: Generate deterministic orbital `CameraPose` trajectories around a 3D scene center for automated preview renders and interactive showcases.
- **WebGL / Three.js Splat Pre-flight Validation**: Validate splat cloud payloads on the backend before streaming heavy 3D assets to `@react-three/drei` or `@mkkellogg/gaussian-splats-3d` viewers.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@react-three/drei`, `@mkkellogg/gaussian-splats-3d`, `gsplat`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `nerfstudio`, `gsplat`, `pycolmap`
- **Local / Open-Weight Models**: Nerfstudio, gsplat

## Python Exports (`external/__init__.py`)

- `AnalyzeSplatsRequest`
- `CameraOrbitRequest`
- `CameraPose`
- `GaussianSplat`
- `PLYHeaderInfo`
- `PLYProperty`
- `ParsePLYHeaderRequest`
- `SplatSceneStats`
- `Vec3`
- `analyze_splat_cloud`
- `generate_orbit_path`
- `parse_ply_header`
- `router`

## FastAPI Routes (`/api/splats-3d`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/splats-3d/parse-ply-header` | `PLYHeaderInfo` | Parse a PLY header and inspect 3D Gaussian Splat attributes. |
| `POST` | `/api/splats-3d/analyze` | `SplatSceneStats` | Compute bounding box, centroid, and attribute statistics for a splat cloud. |
| `POST` | `/api/splats-3d/camera-orbit` | `List[CameraPose]` | Generate an orbital camera trajectory around a 3D scene center. |

## TypeScript Exports (`@workspace/splats-3d`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `parsePlyHeader`
- `analyzeSplatCloud`
- `generateCameraOrbit`

## Quick Start

```ts
import { getPackageMeta, parsePlyHeader, analyzeSplatCloud, generateCameraOrbit } from '@workspace/splats-3d';
```

```python
from splats_3d.external import router, parse_ply_header, analyze_splat_cloud, generate_orbit_path
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_splats_3d.py` |
| **Demo Run** | `python Preview/run_splats_3d.py --demo` |
| **JSON Demo** | `python Preview/run_splats_3d.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
