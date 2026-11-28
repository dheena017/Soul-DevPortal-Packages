# @workspace/motion-2d — 2D Motion Graphics

> **Domain**: 1. Video & Film · **Layer**: Layer 2 · **Python**: `workspace-motion-2d`

2D motion graphics, Lottie, Rive, and UI animation.

## What Is @workspace/motion-2d Used For?

- **Keyframe & Cubic-Bezier Interpolation**: Evaluate scalar and vector animation properties (`position`, `scale`, `opacity`) with linear, ease, and custom cubic-bezier curves.
- **Frame-Rate Timeline Sampling**: Bake `MotionLayer` keyframes into frame-by-frame samples at any target FPS for deterministic video export.
- **Lottie Asset Validation**: Inspect uploaded Lottie JSON payloads to verify version, dimensions, FPS, duration, and layer counts before playback.
- **Hybrid Motion/GSAP/Rive Previews**: Bridge interactive browser animations (`motion`, `gsap`, `@rive-app/react-canvas`) with server-side `rlottie-python` rendering.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `motion`, `gsap`, `lottie-react`, `@rive-app/react-canvas`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `rlottie-python`, `cairosvg`, `movis`

## Python Exports (`motion_2d.external`)

- `AnimatedProperty`
- `CubicBezier`
- `EvaluateRequest`
- `EvaluateResponse`
- `Keyframe`
- `LottieSummary`
- `LottieValidationRequest`
- `MotionLayer`
- `SampleLayerRequest`
- `SampledFrame`
- `evaluate_bezier`
- `interpolate_property`
- `router`
- `sample_timeline`
- `validate_lottie_payload`

## FastAPI Routes

- `POST /api/motion-2d/evaluate` -> `EvaluateResponse` — Evaluate an animated property at a specific timestamp.
- `POST /api/motion-2d/sample-layer` -> `List[SampledFrame]` — Sample all properties of a motion layer at the requested frame rate.
- `POST /api/motion-2d/validate-lottie` -> `LottieSummary` — Validate a Lottie JSON payload and summarize its composition.

## TypeScript Exports (`@workspace/motion-2d`)

**Functions:**
- `getPackageMeta()`
- `lerpScalar(a, b, t)`
- `evaluateProperty(req, baseUrl?)`
- `sampleLayer(req, baseUrl?)`
- `validateLottie(req, baseUrl?)`

**Types:**
- `PackageMeta`
- `EasingType`
- `PropValue`
- `CubicBezier`
- `Keyframe`
- `AnimatedProperty`
- `MotionLayer`
- `LottieSummary`
- `EvaluateRequest`
- `EvaluateResponse`
- `SampleLayerRequest`
- `SampledFrame`
- `LottieValidationRequest`

## Quick Start

```ts
import { getPackageMeta, lerpScalar } from '@workspace/motion-2d';
```

```python
from motion_2d.external import router, interpolate_property, sample_timeline, validate_lottie_payload
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_motion_2d.py` |
| **Demo Run** | `python Preview/run_motion_2d.py --demo` |
| **JSON Demo** | `python Preview/run_motion_2d.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
