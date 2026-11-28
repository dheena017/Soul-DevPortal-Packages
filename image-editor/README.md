# @workspace/image-editor — Image Editing

> **Domain**: 2. Image & Design · **Layer**: Layer 2 · **Python**: `workspace-image-editor`

Crop, filters, and high-speed pyvips/OpenCV image transforms.

## What Is @workspace/image-editor Used For?

- **Non-Destructive Transform Pipelines**: Plan crop, resize (`fit`/`fill`/`exact`), rotation, flip, and color adjustment chains before executing them.
- **Crop & Bounds Validation**: Catch out-of-bounds crop rectangles against source image dimensions early in the UI.
- **Dual `pyvips` + FFmpeg Compilation**: Emit both `pyvips` operation lists and FFmpeg `-vf` filter strings from a single pipeline spec.
- **Browser Cropper Integration**: Pair `react-easy-crop` and `filerobot-image-editor` previews with high-speed backend batch processing.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `react-easy-crop`, `filerobot-image-editor`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `pyvips`, `wand`, `scikit-image`, `opencv-python-headless`

## Python Exports (`image_editor.external`)

- `CropRect`
- `FilterAdjustments`
- `ResizeSpec`
- `RotateFlipSpec`
- `TransformPipeline`
- `TransformPlan`
- `plan_image_transforms`
- `router`

## FastAPI Routes

- `POST /api/image-editor/plan-transforms` -> `TransformPlan` — Validate and plan an image transform pipeline.

## TypeScript Exports (`@workspace/image-editor`)

**Functions:**
- `getPackageMeta()`
- `computeFitDimensions(srcW, srcH, maxW, maxH)`
- `planImageTransforms(pipeline, baseUrl?)`

**Types:**
- `PackageMeta`
- `CropRect`
- `ResizeSpec`
- `RotateFlipSpec`
- `FilterAdjustments`
- `TransformPipeline`
- `TransformPlan`

## Quick Start

```ts
import { getPackageMeta, computeFitDimensions } from '@workspace/image-editor';
```

```python
from image_editor.external import router, plan_image_transforms
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_image_editor.py` |
| **Demo Run** | `python Preview/run_image_editor.py --demo` |
| **JSON Demo** | `python Preview/run_image_editor.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
