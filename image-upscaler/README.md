# @workspace/image-upscaler — Image Upscaling & Restoration

> **Domain**: 2. Image & Design · **Layer**: Layer 2 · **Python**: `workspace-image-upscaler`

4x super-resolution, face restoration, and denoising.

## What Is @workspace/image-upscaler Used For?

- **Tiled 2x/4x Super-Resolution Planning**: Split high-resolution images into padded tile grids so Real-ESRGAN and SwinIR run without GPU OOM errors.
- **Model & VRAM Baseline Discovery**: Query supported super-resolution models (`realesrgan-x4plus`, `realesrgan-x4plus-anime`, `swinir-4x`, `lanczos`) and their VRAM footprints.
- **Face Restoration & Denoising Pipelines**: Configure optional face restoration and denoise strength steps in a unified execution plan.
- **Client/Server Upscale Parity**: Pair browser `@upscalerjs/default-model` previews with backend Real-ESRGAN/Spandrel batch upscaling.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `upscaler`, `@upscalerjs/default-model`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `realesrgan`, `spandrel`, `pyvips`

## Python Exports (`image_upscaler.external`)

- `TileGridPlan`
- `UPSCALE_MODELS`
- `UpscaleModel`
- `UpscaleModelInfo`
- `UpscaleRequest`
- `plan_tiled_upscale`
- `router`

## FastAPI Routes

- `GET /api/image-upscaler/models` -> `Dict[UpscaleModel, UpscaleModelInfo]` — List supported super-resolution models and their VRAM baselines.
- `POST /api/image-upscaler/plan-upscale` -> `TileGridPlan` — Compute a tiled super-resolution execution plan.

## TypeScript Exports (`@workspace/image-upscaler`)

**Functions:**
- `getPackageMeta()`
- `computeTileCount(width, height, tileSize)`
- `fetchUpscaleModels(baseUrl?)`
- `planUpscale(req, baseUrl?)`

**Types:**
- `PackageMeta`
- `UpscaleModel`
- `UpscaleModelInfo`
- `UpscaleRequest`
- `TileGridPlan`

## Quick Start

```ts
import { getPackageMeta, computeTileCount } from '@workspace/image-upscaler';
```

```python
from image_upscaler.external import router, UPSCALE_MODELS, plan_tiled_upscale
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_image_upscaler.py` |
| **Demo Run** | `python Preview/run_image_upscaler.py --demo` |
| **JSON Demo** | `python Preview/run_image_upscaler.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
