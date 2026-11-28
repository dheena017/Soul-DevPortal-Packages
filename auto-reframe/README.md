# @workspace/auto-reframe — Multi-Aspect Auto-Reframe

> **Domain**: 7. Brand, Marketing & E-Commerce · **Layer**: Layer 2 · **Python**: `workspace-auto-reframe`

Safe-zone overlay with YOLO/MediaPipe subject tracking (16:9 -> 9:16).

## What Is @workspace/auto-reframe Used For?
`@workspace/auto-reframe` adapts horizontal video into vertical and square social formats without losing the subject:
1. **Social Aspect-Ratio Conversion**: Computes even-dimension crop boxes for `9:16` (Reels/TikTok/Shorts), `1:1`, `4:5`, `4:3`, and `16:9` targets.
2. **Smoothed Subject Tracking**: Converts YOLO/MediaPipe bounding-box detections into temporally smoothed crop keyframes that keep speakers or products centered.
3. **FFmpeg Crop Filter Export**: Emits ready-to-run `crop=w:h:x:y` filter strings and average crop coordinates for batch video pipelines.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `react-konva`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `ultralytics`, `mediapipe`
- **Local / Open-Weight Models**: YOLO, MediaPipe

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `compute_crop_dimensions`, `compute_reframe_plan`, `router`
- **Models / Types**: `CropKeyframe`, `ReframePlan`, `ReframeRequest`, `SubjectBBox`, `TargetAspectRatio`

```python
from auto_reframe.external import router, compute_crop_dimensions, compute_reframe_plan
```

## FastAPI Routes (`/api/auto-reframe`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/auto-reframe/crop-box` | Compute target even-dimension crop width and height for a given aspect ratio. |
| `POST` | `/api/auto-reframe/plan` | Compute subject-tracked crop keyframes and FFmpeg crop filter. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `getCropBox`, `planAutoReframe`
- **Types**: `CropBoxResult`, `CropKeyframe`, `PackageMeta`, `ReframePlan`, `ReframeRequest`, `SubjectBBox`, `TargetAspectRatio`

```ts
import { getPackageMeta, getCropBox, planAutoReframe } from '@workspace/auto-reframe';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_auto_reframe.py` |
| **Demo Run** | `python Preview/run_auto_reframe.py --demo` |
| **JSON Demo** | `python Preview/run_auto_reframe.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
