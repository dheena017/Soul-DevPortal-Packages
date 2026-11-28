# @workspace/mockups-tryon — Product Mockups & Virtual Try-On

> **Domain**: 7. Brand, Marketing & E-Commerce · **Layer**: Layer 2 · **Python**: `workspace-mockups-tryon`

R3F Decal mockups, OpenCV homography warp, and IDM-VTON.

## What Is @workspace/mockups-tryon Used For?
`@workspace/mockups-tryon` powers e-commerce product visualization and virtual garment try-on:
1. **Print-Ready Mockup Placement**: Computes exact `contain`/`cover` coordinates and effective print DPI for placing artwork onto apparel, mugs, posters, and packaging surfaces.
2. **IDM-VTON Virtual Try-On Planning**: Validates model/garment image aspect ratios, inference steps, and VRAM requirements before running virtual try-on generation.
3. **3D Decal & Canvas Integration**: Provides surface print-zone metadata for React Three Fiber (`@react-three/fiber`) decals and `react-konva` 2D editors.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@react-three/fiber`, `react-konva`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `opencv-python-headless`, `diffusers`
- **Local / Open-Weight Models**: IDM-VTON

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `compute_mockup_placement`, `list_mockup_surfaces`, `plan_virtual_tryon`, `router`
- **Models / Types**: `FitMode`, `GarmentCategory`, `MockupPlacementRequest`, `MockupPlacementResult`, `MockupSurface`, `TryOnPlan`, `TryOnRequest`

```python
from mockups_tryon.external import router, list_mockup_surfaces, plan_virtual_tryon, compute_mockup_placement
```

## FastAPI Routes (`/api/mockups-tryon`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/mockups-tryon/surfaces` | List supported e-commerce product mockup surfaces. |
| `POST` | `/api/mockups-tryon/plan-tryon` | Validate IDM-VTON virtual try-on inputs and target dimensions. |
| `POST` | `/api/mockups-tryon/place-artwork` | Compute artwork placement coordinates and effective print DPI on a mockup surface. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `listMockupSurfaces`, `planVirtualTryOn`, `placeMockupArtwork`
- **Types**: `FitMode`, `GarmentCategory`, `MockupPlacementRequest`, `MockupPlacementResult`, `MockupSurface`, `PackageMeta`, `TryOnPlan`, `TryOnRequest`

```ts
import { getPackageMeta, listMockupSurfaces, planVirtualTryOn, placeMockupArtwork } from '@workspace/mockups-tryon';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_mockups_tryon.py` |
| **Demo Run** | `python Preview/run_mockups_tryon.py --demo` |
| **JSON Demo** | `python Preview/run_mockups_tryon.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
