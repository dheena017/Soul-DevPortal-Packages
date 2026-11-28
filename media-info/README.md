# `@workspace/media-info` (Media Metadata & Inspection)

> **Domain**: 5. Publishing, Live & Management · **Layer**: Layer 2 · **Python**: `workspace-media-info`

MediaInfo.js, EXIF, FFprobe, and pymediainfo inspection.

## What Is @workspace/media-info Used For?
`@workspace/media-info` inspects media containers, streams, and dimensions for ingest and transcode pipelines:
1. **FFprobe JSON Parsing**: Extracts normalized video stream summaries (codec, profile, resolution, FPS, pixel format, bitrate) and audio stream summaries (codec, sample rate, channels, layout).
2. **Container & Bitrate Reporting**: Summarizes filename, container format, duration, byte size, and overall bitrate into a typed `MediaInfoReport`.
3. **Aspect Ratio Simplification**: Computes simplified integer aspect ratios (e.g., `16:9`, `4:3`) from arbitrary pixel dimensions.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `mediainfo.js`, `exifr`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `pymediainfo`, `pillow`, `exifread`

## Python Exports (`external`)

```python
from external import (
    AudioStreamSummary,
    FFprobePayload,
    MediaInfoReport,
    VideoStreamSummary,
    compute_aspect_ratio,
    parse_ffprobe_json,
    router,
)
```

## FastAPI Routes (`/api/media-info`)

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/media-info/parse/ffprobe` | Parse `ffprobe` JSON streams and format metadata (`MediaInfoReport`) |
| `POST` | `/api/media-info/aspect-ratio` | Compute simplified integer aspect ratio for `width` x `height` (`{"aspect_ratio": str}`) |

## TypeScript Exports (`@workspace/media-info`)

```ts
import {
  getPackageMeta,
  createMediaInfoClient,
} from '@workspace/media-info';
```

- **Functions**: `getPackageMeta()`, `createMediaInfoClient(baseUrl?)`
- **Types**: `FFprobePayload`, `VideoStreamSummary`, `AudioStreamSummary`, `MediaInfoReport`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_media_info.py` |
| **Demo Run** | `python Preview/run_media_info.py --demo` |
| **JSON Demo** | `python Preview/run_media_info.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
