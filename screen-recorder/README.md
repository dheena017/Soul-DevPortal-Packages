# @workspace/screen-recorder — Screen & Webcam Recording

> **Domain**: 1. Video & Film · **Layer**: Layer 2 · **Python**: `workspace-screen-recorder`

Browser MediaRecorder capture and WebM-to-MP4 remuxing.

## What Is @workspace/screen-recorder Used For?

- **Browser MediaRecorder Tuning**: Recommend optimal `mimeType` (`vp9`, `vp8`, `av1`, `h264`), video/audio bitrates, and timeslice chunk intervals for screen/webcam capture.
- **Storage & Bandwidth Estimation**: Estimate recording file size (`MB/min`) before starting a capture session.
- **WebM-to-MP4 Remuxing**: Generate FFmpeg commands with `+faststart` moov-atom placement and optional H.264/AAC re-encoding for universal playback.
- **System + Mic Audio Capture**: Plan dual-stream screen recordings with synchronized microphone and tab/system audio.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `react-media-recorder`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`

## Python Exports (`screen_recorder.external`)

- `CaptureConstraints`
- `MediaRecorderProfile`
- `RemuxCommandSpec`
- `RemuxRequest`
- `build_webm_to_mp4_remux`
- `recommend_mediarecorder_profile`
- `router`

## FastAPI Routes

- `POST /api/screen-recorder/profile` -> `MediaRecorderProfile` — Recommend MediaRecorder mimeType and bitrate settings.
- `POST /api/screen-recorder/build-remux` -> `RemuxCommandSpec` — Build FFmpeg command to remux WebM capture into MP4.

## TypeScript Exports (`@workspace/screen-recorder`)

**Functions:**
- `getPackageMeta()`
- `estimateRecordingMb(bitrateKbps, durationSec)`
- `recommendProfile(constraints, baseUrl?)`
- `buildRemuxCommand(req, baseUrl?)`

**Types:**
- `PackageMeta`
- `RecorderCodec`
- `CaptureConstraints`
- `MediaRecorderProfile`
- `RemuxRequest`
- `RemuxCommandSpec`

## Quick Start

```ts
import { getPackageMeta, estimateRecordingMb } from '@workspace/screen-recorder';
```

```python
from screen_recorder.external import router, recommend_mediarecorder_profile, build_webm_to_mp4_remux
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_screen_recorder.py` |
| **Demo Run** | `python Preview/run_screen_recorder.py --demo` |
| **JSON Demo** | `python Preview/run_screen_recorder.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
