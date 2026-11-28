# @workspace/image-maker — Image Creating

> **Domain**: 2. Image & Design · **Layer**: Layer 2 · **Python**: `workspace-image-maker`

Canvas/SVG composition and local FLUX.1/SDXL/ComfyUI generation.

## What Is @workspace/image-maker Used For?

- **Local FLUX.1 & SDXL ComfyUI Workflows**: Generate ready-to-run ComfyUI API node graphs from positive/negative prompts, samplers, and resolution presets.
- **VRAM Estimation & Alignment**: Align latent dimensions to multiples of 8 and estimate required GPU VRAM before queuing diffusion jobs.
- **Programmatic SVG Poster & Card Rendering**: Compose layered `CanvasComposition` specs (rectangles, text, images) into clean SVG documents.
- **Browser Canvas + Server Diffusion**: Combine Konva/Fabric/Satori UI editors with backend Diffusers/PyTorch generation.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `konva`, `react-konva`, `fabric`, `satori`, `html-to-image`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `pillow`, `pycairo`, `diffusers`, `torch`

## Python Exports (`image_maker.external`)

- `CanvasComposition`
- `CanvasLayer`
- `ComfyWorkflowSpec`
- `GenerationPrompt`
- `build_comfyui_workflow`
- `render_canvas_svg`
- `router`

## FastAPI Routes

- `POST /api/image-maker/comfy-workflow` -> `ComfyWorkflowSpec` — Generate a ComfyUI API node graph for FLUX.1 or SDXL.
- `POST /api/image-maker/compose-svg` -> `Response (image/svg+xml)` — Render a layered CanvasComposition into an SVG document.

## TypeScript Exports (`@workspace/image-maker`)

**Functions:**
- `getPackageMeta()`
- `alignToMultipleOf8(value)`
- `buildComfyWorkflow(prompt, baseUrl?)`
- `composeSvg(comp, baseUrl?)`

**Types:**
- `PackageMeta`
- `ModelPreset`
- `GenerationPrompt`
- `ComfyWorkflowSpec`
- `CanvasLayer`
- `CanvasComposition`

## Quick Start

```ts
import { getPackageMeta, alignToMultipleOf8 } from '@workspace/image-maker';
```

```python
from image_maker.external import router, build_comfyui_workflow, render_canvas_svg
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_image_maker.py` |
| **Demo Run** | `python Preview/run_image_maker.py --demo` |
| **JSON Demo** | `python Preview/run_image_maker.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
