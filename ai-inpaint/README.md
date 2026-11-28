# @workspace/ai-inpaint — AI Motion Brush & Inpainting

> **Domain**: 6. Generative AI & Avatars · **Layer**: Layer 2 · **Python**: `workspace-ai-inpaint`

Konva mask/motion brush with SAM2, ProPainter, Kling 4.0 & MiniMax H3.

## What Is @workspace/ai-inpaint Used For?
`@workspace/ai-inpaint` powers interactive object removal, mask authoring, and video inpainting workflows:
1. **Konva Brush-to-Mask Conversion**: Converts `react-konva` freehand `[x1, y1, ...]` brush strokes into normalized `MaskRegion` polygons or bounding boxes.
2. **Alpha-Mask SVG Rendering**: Generates black/white alpha-mask SVGs from mask regions for previewing or feeding diffusion/inpainting pipelines.
3. **Temporal Video Chunking & Fallback**: Plans overlapping temporal frame chunks for ProPainter/SAM2, estimates VRAM, and generates FFmpeg `delogo` fallback filters.
4. **Hardware-Aware Model Routing**: Recommends local (SAM 2, ProPainter) or cloud (Kling 4.0, MiniMax H3) models based on VRAM and frame resolution.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `react-konva`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `sam2`, `propainter`, `diffusers`
- **Local / Open-Weight Models**: SAM 2, ProPainter
- **Cloud APIs**: Kling 4.0, MiniMax H3

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `build_temporal_chunks`, `compute_region_area`, `get_health`, `list_inpaint_models`, `plan_inpaint_job`, `polygon_area`, `recommend_inpaint_model`, `render_mask_svg`, `router`, `stroke_to_mask_region`
- **Models / Types**: `FrameChunk`, `InpaintHealthStatus`, `InpaintJobPlan`, `InpaintJobRequest`, `InpaintModelRecommendation`, `InpaintModelRecommendationRequest`, `InpaintModelSpec`, `InpaintTarget`, `KonvaStrokeRequest`, `MaskBBox`, `MaskPoint`, `MaskRegion`, `MaskShape`, `MaskSvgRequest`, `MaskSvgResult`

```python
from external import (
    router,
    list_inpaint_models,
    recommend_inpaint_model,
    stroke_to_mask_region,
    render_mask_svg,
    plan_inpaint_job,
)
```

## FastAPI Routes (`/api/ai-inpaint`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/ai-inpaint/health` | Report ai-inpaint service status and registered model count. |
| `GET` | `/api/ai-inpaint/models` | List registered segmentation and video inpainting models (optional `target` query). |
| `POST` | `/api/ai-inpaint/recommend` | Recommend the best segmentation or video inpainting model for VRAM and resolution. |
| `POST` | `/api/ai-inpaint/plan` | Validate mask geometry and compute temporal chunking plan + FFmpeg `delogo` fallback. |
| `POST` | `/api/ai-inpaint/stroke-to-mask` | Convert a `react-konva` flat `[x1, y1, ...]` brush stroke into a `MaskRegion`. |
| `POST` | `/api/ai-inpaint/mask-svg` | Render `MaskRegion` items into a black/white alpha-mask SVG. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `konvaPointsToMaskPoints`, `computePolygonArea`, `getAiInpaintHealth`, `listInpaintModels`, `recommendInpaintModel`, `planInpaintJob`, `strokeToMask`, `renderMaskSvg`, `createAiInpaintClient`
- **Types**: `AiInpaintClient`, `FrameChunk`, `InpaintHealthStatus`, `InpaintJobPlan`, `InpaintJobRequest`, `InpaintModelRecommendation`, `InpaintModelRecommendationRequest`, `InpaintModelSpec`, `InpaintTarget`, `KonvaStrokeRequest`, `MaskBBox`, `MaskPoint`, `MaskRegion`, `MaskShape`, `MaskSvgRequest`, `MaskSvgResult`, `PackageMeta`

```ts
import {
  createAiInpaintClient,
  konvaPointsToMaskPoints,
  computePolygonArea,
} from '@workspace/ai-inpaint';

const client = createAiInpaintClient('http://localhost:8000');
const region = await client.strokeToMask({
  flat_points: [10, 10, 120, 10, 120, 80],
  stroke_width: 16,
  frame_width: 1280,
  frame_height: 720,
});
const svg = await client.maskSvg({ frame_width: 1280, frame_height: 720, regions: [region] });
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
npx tsc --noEmit
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_inpaint.py` |
| **Demo Run** | `python Preview/run_ai_inpaint.py --demo` |
| **JSON Demo** | `python Preview/run_ai_inpaint.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
