# `@workspace/podcast-studio` (Podcast & Voice Recording)

> **Domain**: 3. Audio & Music · **Layer**: Layer 2 · **Python**: `workspace-podcast-studio`

Browser voice capture and LUFS loudness mastering.

## What Is @workspace/podcast-studio Used For?
`@workspace/podcast-studio` standardizes podcast mastering and episode chapter publishing:
1. **Broadcast & Podcast Loudness Targets**: Provides standard LUFS, true-peak, and LRA presets (`podcast_standard`, `streaming_loud`, `broadcast_ebu_r128`).
2. **Two-Pass FFmpeg Loudnorm Planning**: Generates pass-1 measurement and pass-2 linear/dynamic normalization filter strings and CLI commands.
3. **Multi-Format Chapter Export**: Converts timestamped chapter markers into `FFMETADATA1`, Podlove JSON, or WebVTT files for podcast feeds and web players.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19 + Vite 8 + Tailwind 4
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `pyloudnorm`, `pedalboard`

## Python Exports (`external`)

```python
from external import (
    ChapterExportResult,
    ChapterFormat,
    ChapterMarker,
    LoudnessMeasurements,
    LoudnessPreset,
    LoudnormTwoPassPlan,
    MasteringRequest,
    build_loudnorm_two_pass,
    export_chapters,
    list_loudness_presets,
    router,
)
```

## FastAPI Routes (`/api/podcast-studio`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/podcast-studio/targets` | List standard podcast & broadcast LUFS/true-peak presets (`Dict[str, Dict[str, float]]`) |
| `POST` | `/api/podcast-studio/mastering/loudnorm-plan` | Generate two-pass FFmpeg `loudnorm` commands (`LoudnormTwoPassPlan`) |
| `POST` | `/api/podcast-studio/chapters/export` | Export chapter markers to `FFMETADATA1`, Podlove JSON, or WebVTT (`ChapterExportResult`) |

## TypeScript Exports (`@workspace/podcast-studio`)

```ts
import {
  getPackageMeta,
  createPodcastStudioClient,
} from '@workspace/podcast-studio';
```

- **Functions**: `getPackageMeta()`, `createPodcastStudioClient(baseUrl?)`
- **Types**: `LoudnessPreset`, `ChapterFormat`, `LoudnessMeasurements`, `MasteringRequest`, `LoudnormTwoPassPlan`, `ChapterMarker`, `ChapterExportResult`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_podcast_studio.py` |
| **Demo Run** | `python Preview/run_podcast_studio.py --demo` |
| **JSON Demo** | `python Preview/run_podcast_studio.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
