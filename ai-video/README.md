# @workspace/ai-video — Text & Image-to-Video

> **Domain**: 6. Generative AI & Avatars · **Layer**: Layer 2 · **Python**: `workspace-ai-video`

Local (LTX-2.5, Wan 2.2, HunyuanVideo, CogVideoX) & Cloud (Veo 3.1, Seedance, Kling, Runway).

## What Is @workspace/ai-video Used For?
`@workspace/ai-video` provides model selection, resolution alignment, and pre-flight cost/VRAM validation for text-to-video and image-to-video pipelines:
1. **Hardware-Aware Model Routing**: Automatically recommends the best local open-weight (LTX-2.5, Wan 2.2, HunyuanVideo) or cloud (Veo 3.1, Kling, Runway) model for a user's GPU VRAM budget and target duration.
2. **Diffusion Resolution Snapping**: Snaps arbitrary canvas or aspect-ratio dimensions to each model's required `dimension_step` (e.g., multiples of 16 or 32) and max bounds before dispatching inference.
3. **Pre-Flight Cost & Frame Validation**: Estimates per-second cloud API spend, VRAM footprint, and normalized frame counts while catching invalid FPS or missing image-to-video support early.
4. **Unified Studio Client**: Exposes both standalone fetch helpers and `createAiVideoClient()` for React/TanStack Query frontends.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@tanstack/react-query`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `httpx`, `diffusers`, `torch`, `google-genai`, `fal-client`
- **Local / Open-Weight Models**: LTX-2.5, Wan 2.2, HunyuanVideo 1.5, CogVideoX-1.5
- **Cloud APIs**: Veo 3.1, Seedance 2.5, Wan 3.0, Kling 4.0, Runway Gen-4.5

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `get_health`, `get_model`, `list_models`, `recommend_video_model`, `snap_resolution`, `validate_generation_request`, `router`
- **Models / Types**: `DeploymentTarget`, `SnapResolutionRequest`, `SnapResolutionResult`, `VideoGenRequest`, `VideoHealthStatus`, `VideoModelRecommendation`, `VideoModelRecommendationRequest`, `VideoModelSpec`, `VideoValidationResult`

```python
from external import (
    router,
    list_models,
    get_model,
    snap_resolution,
    recommend_video_model,
    validate_generation_request,
)
```

## FastAPI Routes (`/api/ai-video`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/ai-video/health` | Report ai-video service status and registered model count. |
| `GET` | `/api/ai-video/models` | List registered local and cloud video generation models (optional `target` query). |
| `GET` | `/api/ai-video/models/{model_id}` | Get specifications for a specific video generation model. |
| `POST` | `/api/ai-video/recommend` | Recommend the best local or cloud video model for VRAM, cost, resolution, and duration. |
| `POST` | `/api/ai-video/snap-resolution` | Snap target width/height to valid model bounds and `dimension_step`. |
| `POST` | `/api/ai-video/validate` | Validate generation parameters, VRAM, and cost for a video request. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `snapDimension`, `getAiVideoHealth`, `listVideoModels`, `getVideoModel`, `recommendVideoModel`, `snapVideoResolution`, `validateVideoRequest`, `createAiVideoClient`
- **Types**: `AiVideoClient`, `DeploymentTarget`, `PackageMeta`, `SnapResolutionRequest`, `SnapResolutionResult`, `VideoGenRequest`, `VideoHealthStatus`, `VideoModelRecommendation`, `VideoModelRecommendationRequest`, `VideoModelSpec`, `VideoValidationResult`

```ts
import { createAiVideoClient, snapDimension } from '@workspace/ai-video';

const client = createAiVideoClient('http://localhost:8000');
const snapped = await client.snapResolution({ model_id: 'ltx-2.5', target_width: 1270, target_height: 750 });
const rec = await client.recommendModel({ available_vram_gb: 16, duration_sec: 5, fps: 24 });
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
| **Script Run (Interactive)** | `python Preview/run_ai_video.py` |
| **Demo Run** | `python Preview/run_ai_video.py --demo` |
| **JSON Demo** | `python Preview/run_ai_video.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
