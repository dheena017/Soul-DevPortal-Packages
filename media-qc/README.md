# @workspace/media-qc — Media Quality Metrics

> **Domain**: 13. Testing, Evals & Telemetry · **Layer**: Layer 2 · **Python**: `workspace-media-qc`

SSIM, PSNR, VMAF, and LUFS automated media quality checks.

## What Is @workspace/media-qc Used For?
- **Automated Broadcast & Streaming QC**: Validate `MediaProbeInput` payloads against EBU-R128 / ITU-R BS.1770 loudness, true-peak, resolution, framerate, and codec rules (`inspectMediaQc`).
- **Audio Loudness Compliance**: Check LUFS loudness targets and tolerances in the browser (`isBroadcastLoudnessOk`) before uploading or publishing audio/video assets.
- **Resolution Tier Classification**: Label video dimensions as `4K UHD`, `1080p FHD`, `720p HD`, or `SD` (`getResolutionLabel`) in media asset tables and uploaders.
- **Ingest Pipeline Quality Gates**: Block non-compliant media encodes early by scoring assets and surfacing structured `QCFinding` errors and warnings.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `opencv-python-headless`, `scikit-image`)

## Python Exports (`media_qc.external`)
- **Router**: `router`
- **Functions / Classes**: `get_health`, `inspect_media_qc`
- **Models / Enums**: `MediaKind`, `MediaProbeInput`, `MediaQCHealthStatus`, `MediaQCReport`, `QCFinding`, `QCProfile`, `QCSeverity`

## FastAPI Routes
- `GET /api/media-qc/health` -> `MediaQCHealthStatus` — Report media-qc service status.
- `POST /api/media-qc/inspect` -> `MediaQCReport` — Run broadcast and streaming QC checks on a media probe payload.

## TypeScript Exports (`@workspace/media-qc`)
- **Functions**: `getPackageMeta`, `isBroadcastLoudnessOk`, `getResolutionLabel`, `fetchMediaQCHealth`, `inspectMediaQc`
- **Types**: `MediaKind`, `MediaProbeInput`, `MediaQCHealthStatus`, `MediaQCReport`, `PackageMeta`, `QCFinding`, `QCSeverity`

## Quick Start

```ts
import { getPackageMeta, isBroadcastLoudnessOk, getResolutionLabel } from '@workspace/media-qc';
```

```python
from media_qc.external import router, inspect_media_qc
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_media_qc.py` |
| **Demo Run** | `python Preview/run_media_qc.py --demo` |
| **JSON Demo** | `python Preview/run_media_qc.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
