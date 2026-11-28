# @workspace/bg-remover — Background Removal & Inpainting

> **Domain**: 2. Image & Design · **Layer**: Layer 2 · **Python**: `workspace-bg-remover`

WASM/local background removal and mask-based object inpainting.

## What Is @workspace/bg-remover Used For?

- **Alpha Matting & Segmentation Planning**: Validate foreground/background thresholds, erosion, and feathering across `u2net`, `isnet-general-use`, `rmbg-1.4`, and `modnet`.
- **Memory & Input Size Estimation**: Estimate working memory before running WASM (`@imgly/background-removal`) or local `rembg` segmentation.
- **Tight Bounding Box & Mask Analytics**: Compute foreground pixel ratios and tight `[minX, minY, maxX, maxY]` crop bounds from 2D alpha masks.
- **Object Inpainting Prep**: Produce clean binary/alpha masks ready for `iopaint`, Segment Anything, or Diffusers inpainting pipelines.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@imgly/background-removal`, `react-konva`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `rembg`, `iopaint`, `segment-anything`, `diffusers`

## Python Exports (`bg_remover.external`)

- `AnalyzeMaskRequest`
- `MaskMetrics`
- `MattingConfig`
- `MattingPlan`
- `PlanMattingRequest`
- `SegmentationModel`
- `analyze_alpha_mask`
- `plan_background_removal`
- `router`

## FastAPI Routes

- `POST /api/bg-remover/plan-matting` -> `MattingPlan` — Validate matting thresholds and estimate WASM/local segmentation plan.
- `POST /api/bg-remover/analyze-mask` -> `MaskMetrics` — Compute foreground ratio and tight bounding box from a 2D alpha mask.

## TypeScript Exports (`@workspace/bg-remover`)

**Functions:**
- `getPackageMeta()`
- `isForegroundPixel(alpha, threshold?)`
- `planMatting(req, baseUrl?)`
- `analyzeMask(req, baseUrl?)`

**Types:**
- `PackageMeta`
- `SegmentationModel`
- `MattingConfig`
- `PlanMattingRequest`
- `MattingPlan`
- `AnalyzeMaskRequest`
- `MaskMetrics`

## Quick Start

```ts
import { getPackageMeta, isForegroundPixel } from '@workspace/bg-remover';
```

```python
from bg_remover.external import router, plan_background_removal, analyze_alpha_mask
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_bg_remover.py` |
| **Demo Run** | `python Preview/run_bg_remover.py --demo` |
| **JSON Demo** | `python Preview/run_bg_remover.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
