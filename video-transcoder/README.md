# @workspace/video-transcoder — Video Transcoding & Compression

> **Domain**: 1. Video & Film · **Layer**: Layer 2 · **Python**: `workspace-video-transcoder`

Hardware-accelerated NVENC/VAAPI/VideoToolbox & HLS transcoding.

## What Is @workspace/video-transcoder Used For?

- **GPU-Accelerated Transcoding**: Generate FFmpeg commands for NVIDIA NVENC, Linux VAAPI, Apple VideoToolbox, or CPU libx264/libx265/libsvtav1.
- **HLS Adaptive Bitrate (ABR) Ladders**: Compute multi-resolution streaming ladders (1080p down to 360p) capped at the source video height.
- **Codec Compatibility Guardrails**: Validate hardware/codec combinations (e.g., preventing unsupported VideoToolbox AV1 requests) before spawning FFmpeg.
- **HLS Segment Packaging**: Configure `.m3u8` playlist and segment durations for adaptive web video delivery.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@ffmpeg/ffmpeg`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `python-ffmpeg-video-streaming`

## Python Exports (`video_transcoder.external`)

- `ABRLadderRung`
- `HWAccelBackend`
- `TranscodeCommandSpec`
- `TranscodeProfile`
- `VideoCodec`
- `build_transcode_command`
- `generate_hls_abr_ladder`
- `resolve_encoder`
- `router`

## FastAPI Routes

- `GET /api/video-transcoder/abr-ladder` -> `List[ABRLadderRung]` — Return an HLS adaptive bitrate ladder capped at source_height.
- `POST /api/video-transcoder/build-command` -> `TranscodeCommandSpec` — Build an FFmpeg hardware-accelerated or CPU transcode command.

## TypeScript Exports (`@workspace/video-transcoder`)

**Functions:**
- `getPackageMeta()`
- `isHardwareAccelerated(backend)`
- `supportsCodecOnBackend(backend, codec)`
- `fetchAbrLadder(sourceHeight?, baseUrl?)`
- `buildTranscodeCommand(profile, baseUrl?)`

**Types:**
- `PackageMeta`
- `HWAccelBackend`
- `VideoCodec`
- `TranscodeProfile`
- `ABRLadderRung`
- `TranscodeCommandSpec`

## Quick Start

```ts
import { getPackageMeta, isHardwareAccelerated, supportsCodecOnBackend } from '@workspace/video-transcoder';
```

```python
from video_transcoder.external import router, build_transcode_command, generate_hls_abr_ladder, resolve_encoder
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_video_transcoder.py` |
| **Demo Run** | `python Preview/run_video_transcoder.py --demo` |
| **JSON Demo** | `python Preview/run_video_transcoder.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
