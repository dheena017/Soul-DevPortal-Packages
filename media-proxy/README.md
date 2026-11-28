# @workspace/media-proxy — Proxy Generation & Caching

> **Domain**: 9. Studio Workflow & Delivery · **Layer**: Layer 2 · **Python**: `workspace-media-proxy`

IndexedDB client cache, HLS.js, and ultrafast 720p/540p FFmpeg proxies.

## What Is `@workspace/media-proxy` Used For?

- **Lightweight Editing Proxies**: Compute aspect-preserving target dimensions, bitrates, and estimated file sizes for `edit_720p`, `review_1080p`, `mobile_480p`, and `prores_proxy` presets.
- **Deterministic FFmpeg Command Generation**: Build reproducible FFmpeg CLI argument arrays for background transcoding workers without hand-crafting codec flags.
- **Storage & Bandwidth Budgeting**: Estimate proxy output size in megabytes from source duration and preset bitrates before uploading or caching to IndexedDB.
- **Browser Timeline Scrubbing**: Prepare smooth, low-latency proxy streams for `hls.js` and `idb-keyval` client caches when working with heavy 4K/8K camera originals.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `idb-keyval`, `hls.js`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiofiles`

## Python Exports (`external/__init__.py`)

- `FFmpegCommandRequest`
- `FFmpegCommandSpec`
- `ProxyPlanRequest`
- `ProxyPreset`
- `ProxyProfilePlan`
- `SourceMediaSpec`
- `build_ffmpeg_args`
- `compute_scaled_dimensions`
- `plan_proxy_transcode`
- `router`

## FastAPI Routes (`/api/media-proxy`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/media-proxy/plan` | `ProxyProfilePlan` | Compute a proxy transcode profile and estimated file size. |
| `POST` | `/api/media-proxy/ffmpeg-args` | `FFmpegCommandSpec` | Generate deterministic FFmpeg CLI arguments for a proxy transcode. |

## TypeScript Exports (`@workspace/media-proxy`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `planProxyTranscode`
- `buildFfmpegArgs`

## Quick Start

```ts
import { getPackageMeta, planProxyTranscode, buildFfmpegArgs } from '@workspace/media-proxy';
```

```python
from media_proxy.external import router, plan_proxy_transcode, build_ffmpeg_args, compute_scaled_dimensions
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_media_proxy.py` |
| **Demo Run** | `python Preview/run_media_proxy.py --demo` |
| **JSON Demo** | `python Preview/run_media_proxy.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
