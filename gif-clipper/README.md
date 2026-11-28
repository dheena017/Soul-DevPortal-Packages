# @workspace/gif-clipper — GIF & Short-Form Clipping

> **Domain**: 1. Video & Film · **Layer**: Layer 2 · **Python**: `workspace-gif-clipper`

Palette-optimized GIF, sticker, and short clip exporter.

## What Is @workspace/gif-clipper Used For?

- **Two-Pass Palettegen/Paletteuse GIFs**: Build FFmpeg `palettegen`/`paletteuse` filter graphs for crisp, low-banding animated GIFs from video clips.
- **Slack/Discord Sticker Presets**: Fetch built-in size, FPS, and color-depth presets tuned for chat stickers and social embeds.
- **Dithering & Frame Budget Control**: Tune Bayer, Floyd-Steinberg, or Sierra2_4a dithering and estimate total output frame counts before rendering.
- **Browser & Backend Export Parity**: Drive `@ffmpeg/ffmpeg` in the browser or Pillow/ImageIO on the server with identical export configs.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@ffmpeg/ffmpeg`, `gif.js`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `imageio`, `pillow`

## Python Exports (`gif_clipper.external`)

- `GIF_PRESETS`
- `GifCommandSpec`
- `GifExportConfig`
- `GifPreset`
- `build_palette_gif_command`
- `router`

## FastAPI Routes

- `GET /api/gif-clipper/presets` -> `Dict[str, GifPreset]` — Return built-in GIF & sticker export presets.
- `POST /api/gif-clipper/build-command` -> `GifCommandSpec` — Build a palettegen/paletteuse FFmpeg command for GIF export.

## TypeScript Exports (`@workspace/gif-clipper`)

**Functions:**
- `getPackageMeta()`
- `estimateGifFrameCount(durationSec, fps)`
- `fetchGifPresets(baseUrl?)`
- `buildGifCommand(cfg, baseUrl?)`

**Types:**
- `PackageMeta`
- `DitherMode`
- `GifPreset`
- `GifExportConfig`
- `GifCommandSpec`

## Quick Start

```ts
import { getPackageMeta, estimateGifFrameCount } from '@workspace/gif-clipper';
```

```python
from gif_clipper.external import router, GIF_PRESETS, build_palette_gif_command
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_gif_clipper.py` |
| **Demo Run** | `python Preview/run_gif_clipper.py --demo` |
| **JSON Demo** | `python Preview/run_gif_clipper.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
