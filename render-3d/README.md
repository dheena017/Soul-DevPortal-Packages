# `@workspace/render-3d` (3D Rendering & Animation)

> **Domain**: 4. 3D & Spatial · **Layer**: Layer 2 · **Python**: `workspace-render-3d`

Post-processing, Theatre.js timelines, and headless Cycles/EEVEE.

## What Is @workspace/render-3d Used For?
`@workspace/render-3d` plans and configures headless Blender 3D rendering jobs:
1. **Render Engine Presets**: Exposes pre-tuned Cycles and EEVEE Next presets for fast previews or production-quality frames.
2. **Headless Blender CLI & `bpy` Overrides**: Generates CLI arguments and Python `bpy` overrides for resolution, sample count, denoiser (`OPENIMAGEDENOISE`, `OPTIX`), and color transforms (`AgX`, `Filmic`).
3. **Frame Time Estimation**: Estimates per-frame and total render duration across multi-frame animation ranges.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@react-three/fiber`, `@react-three/postprocessing`, `theatre.js`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `bpy`, `pyrender`

## Python Exports (`external`)

```python
from external import (
    ColorTransform,
    DenoiseBackend,
    RenderEngine,
    RenderJobSpec,
    RenderPresetRequest,
    build_render_job,
    estimate_seconds_per_frame,
    list_render_presets,
    router,
)
```

## FastAPI Routes (`/api/render-3d`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/render-3d/presets` | List Cycles and EEVEE Next render presets (`Dict[str, Dict[str, object]]`) |
| `POST` | `/api/render-3d/render/plan` | Build headless Blender CLI command and `bpy` overrides for a render job (`RenderJobSpec`) |

## TypeScript Exports (`@workspace/render-3d`)

```ts
import {
  getPackageMeta,
  createRender3dClient,
} from '@workspace/render-3d';
```

- **Functions**: `getPackageMeta()`, `createRender3dClient(baseUrl?)`
- **Types**: `RenderEngine`, `DenoiseBackend`, `ColorTransform`, `RenderPresetRequest`, `RenderJobSpec`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_render_3d.py` |
| **Demo Run** | `python Preview/run_render_3d.py --demo` |
| **JSON Demo** | `python Preview/run_render_3d.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
