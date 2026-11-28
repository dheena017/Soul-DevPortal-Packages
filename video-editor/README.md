# @workspace/video-editor — Video Editing

> **Domain**: 1. Video & Film · **Layer**: Layer 2 · **Python**: `workspace-video-editor`

Timeline video editing with FFmpeg WASM & PyAV.

## What Is @workspace/video-editor Used For?

- **Non-Linear Timeline Editing (NLE)**: Manage multi-track video/audio Edit Decision Lists (EDLs) with clip trimming, speed scaling, and volume control.
- **SMPTE & Millisecond Timecode Parsing**: Convert between `HH:MM:SS.mmm` / `HH:MM:SS:FF` timecodes, seconds, and frame indices.
- **Overlap & Track Validation**: Catch clip collisions, missing track references, and invalid in/out points before rendering.
- **FFmpeg Filter Graph Generation**: Compile validated EDLs into `filter_complex` trim/concat commands for FFmpeg WASM or PyAV.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@ffmpeg/ffmpeg`, `@ffmpeg/util`, `@xzdarcy/react-timeline-editor`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `av`

## Python Exports (`video_editor.external`)

- `ClipItem`
- `EDLValidationResult`
- `FFmpegBuildRequest`
- `FFmpegCommandSpec`
- `TimecodeParseRequest`
- `TimecodeParseResponse`
- `TimelineEDL`
- `TrackSpec`
- `build_ffmpeg_trim_concat`
- `format_timecode`
- `parse_timecode`
- `router`
- `validate_edl`

## FastAPI Routes

- `POST /api/video-editor/parse-timecode` -> `TimecodeParseResponse` — Parse HH:MM:SS.mmm or HH:MM:SS:FF timecodes to seconds and frame count.
- `POST /api/video-editor/validate-edl` -> `EDLValidationResult` — Validate an edit decision list for overlaps and track references.
- `POST /api/video-editor/build-ffmpeg` -> `FFmpegCommandSpec` — Build an FFmpeg filter_complex trim/concat command from an EDL.

## TypeScript Exports (`@workspace/video-editor`)

**Functions:**
- `getPackageMeta()`
- `formatTimecodeMs(seconds)`
- `getClipDurationSec(clip)`
- `parseTimecode(req, baseUrl?)`
- `validateEdl(edl, baseUrl?)`
- `buildFfmpegCommand(req, baseUrl?)`

**Types:**
- `PackageMeta`
- `TrackSpec`
- `ClipItem`
- `TimelineEDL`
- `EDLValidationResult`
- `FFmpegCommandSpec`
- `TimecodeParseRequest`
- `TimecodeParseResponse`
- `FFmpegBuildRequest`

## Quick Start

```ts
import { getPackageMeta, formatTimecodeMs, getClipDurationSec } from '@workspace/video-editor';
```

```python
from video_editor.external import router, parse_timecode, validate_edl, build_ffmpeg_trim_concat
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_video_editor.py` |
| **Demo Run** | `python Preview/run_video_editor.py --demo` |
| **JSON Demo** | `python Preview/run_video_editor.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
