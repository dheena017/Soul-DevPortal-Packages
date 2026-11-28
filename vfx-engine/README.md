# @workspace/vfx-engine — VFX & Compositing

> **Domain**: 1. Video & Film · **Layer**: Layer 2 · **Python**: `workspace-vfx-engine`

WebGL compositing, chromakey, and MediaPipe tracking.

## What Is @workspace/vfx-engine Used For?

- **Green/Blue Screen Chromakeying**: Generate FFmpeg `chromakey`/`despill` filter strings and WebGL GLSL uniforms from RGB key colors and similarity thresholds.
- **Rotoscoping & Polygon Masks**: Validate normalized polygon masks, compute coverage area, and configure feathering/inversion.
- **2D Motion Tracking & Stabilization**: Smooth noisy frame-by-frame tracking points and estimate the crop margin needed for video stabilization.
- **PixiJS & OpenCV Compositing**: Pair real-time browser WebGL previews (`pixi.js`) with backend OpenCV/MediaPipe processing.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `pixi.js`, `@pixi/react`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `opencv-python-headless`, `mediapipe`

## Python Exports (`vfx_engine.external`)

- `ChromakeyConfig`
- `MaskPolygon`
- `MaskValidationResult`
- `RGBColor`
- `SmoothTrackRequest`
- `StabilizationPlan`
- `TrackPoint`
- `VFXFilterResult`
- `build_chromakey_spec`
- `rgb_to_yuv`
- `router`
- `smooth_track_points`
- `validate_mask_polygon`

## FastAPI Routes

- `POST /api/vfx-engine/chromakey` -> `VFXFilterResult` — Generate FFmpeg chromakey/despill filter and WebGL uniforms.
- `POST /api/vfx-engine/validate-mask` -> `MaskValidationResult` — Validate a normalized polygon mask and compute its area.
- `POST /api/vfx-engine/smooth-track` -> `StabilizationPlan` — Smooth 2D tracking points and compute stabilization crop margin.

## TypeScript Exports (`@workspace/vfx-engine`)

**Functions:**
- `getPackageMeta()`
- `rgbToHex(color)`
- `buildChromakey(cfg, baseUrl?)`
- `validateMask(mask, baseUrl?)`
- `smoothTrack(req, baseUrl?)`

**Types:**
- `PackageMeta`
- `RGBColor`
- `ChromakeyConfig`
- `VFXFilterResult`
- `MaskPolygon`
- `MaskValidationResult`
- `TrackPoint`
- `SmoothTrackRequest`
- `StabilizationPlan`

## Quick Start

```ts
import { getPackageMeta, rgbToHex } from '@workspace/vfx-engine';
```

```python
from vfx_engine.external import router, build_chromakey_spec, validate_mask_polygon, smooth_track_points
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_vfx_engine.py` |
| **Demo Run** | `python Preview/run_vfx_engine.py --demo` |
| **JSON Demo** | `python Preview/run_vfx_engine.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
