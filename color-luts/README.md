# @workspace/color-luts — Color Grading & LUTs

> **Domain**: 1. Video & Film · **Layer**: Layer 2 · **Python**: `workspace-color-luts`

Three.js LUT shader passes, 3D LUTs, and tone mapping.

## What Is @workspace/color-luts Used For?

- **`.cube` 3D LUT Parsing & Validation**: Parse Adobe `.cube` LUT files to verify `LUT_3D_SIZE`, domain bounds, and entry counts before applying grades.
- **Cinematic Color Grading**: Configure exposure, contrast, saturation, gamma, and custom LUT paths in a unified `ColorGradeConfig`.
- **HDR-to-SDR Tone Mapping**: Apply ACES, Reinhard, or Hable tone-mapping curves across both Three.js WebGL shaders and FFmpeg `eq`/`lut3d`/`tonemap` pipelines.
- **Real-Time Browser Preview + Export Parity**: Drive Three.js shader uniforms in the studio UI while compiling identical FFmpeg filter chains for final video export.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `three`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `colour-science`, `pillow-lut`

## Python Exports (`color_luts.external`)

- `ColorFilterResult`
- `ColorGradeConfig`
- `CubeLUTMetadata`
- `CubeParseRequest`
- `build_color_grade_filter`
- `parse_cube_lut`
- `router`

## FastAPI Routes

- `POST /api/color-luts/parse-cube` -> `CubeLUTMetadata` — Parse and validate a .cube 3D LUT file.
- `POST /api/color-luts/build-grade` -> `ColorFilterResult` — Build FFmpeg eq/lut3d/tonemap filter chain and Three.js uniforms.

## TypeScript Exports (`@workspace/color-luts`)

**Functions:**
- `getPackageMeta()`
- `createNeutralGrade()`
- `parseCubeLut(req, baseUrl?)`
- `buildColorGrade(cfg, baseUrl?)`

**Types:**
- `PackageMeta`
- `ToneMapMode`
- `CubeParseRequest`
- `CubeLUTMetadata`
- `ColorGradeConfig`
- `ColorFilterResult`

## Quick Start

```ts
import { getPackageMeta, createNeutralGrade } from '@workspace/color-luts';
```

```python
from color_luts.external import router, parse_cube_lut, build_color_grade_filter
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_color_luts.py` |
| **Demo Run** | `python Preview/run_color_luts.py --demo` |
| **JSON Demo** | `python Preview/run_color_luts.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
