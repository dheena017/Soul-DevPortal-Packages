# @workspace/text-video-edit — Text-Based Video Editing

> **Domain**: 6. Generative AI & Avatars · **Layer**: Layer 2 · **Python**: `workspace-text-video-edit`

Word-linked Tiptap transcript editor driving FFmpeg EDL cuts.

## What Is @workspace/text-video-edit Used For?
`@workspace/text-video-edit` turns transcript edits into frame-accurate video cuts:
1. **Text-Driven Video Editing**: Diffs word-level WhisperX timestamps against an edited Tiptap transcript so deleting words in a document cuts the corresponding video/audio segments.
2. **Smart Padding & Gap Merging**: Applies configurable pre/post-cut padding and merges tiny silence gaps to avoid jarring jump cuts.
3. **FFmpeg Filter Generation**: Compiles kept `TimeRange[]` intervals directly into `select`, `aselect`, and `filter_complex` expressions for headless rendering.
4. **Podcast & Interview Cleanup**: Rapidly removes filler words, retakes, and dead air while reporting total time saved.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@tiptap/react`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `whisperx`
- **Local / Open-Weight Models**: WhisperX

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `build_ffmpeg_select_expr`, `diff_transcript_to_edl`, `router`
- **Models / Types**: `EDLAction`, `EDLCutEntry`, `TextVideoEditPlan`, `TimeRange`, `TranscriptEditRequest`, `WordToken`

```python
from text_video_edit.external import router, diff_transcript_to_edl, build_ffmpeg_select_expr
```

## FastAPI Routes (`/api/text-video-edit`)

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/text-video-edit/diff-edl` | Compute word-level transcript diff, kept/cut time ranges, and FFmpeg filters. |
| `POST` | `/api/text-video-edit/ffmpeg-filter` | Generate FFmpeg `select`/`aselect`/`filter_complex` strings from kept time ranges. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `diffTranscriptToEDL`, `generateFfmpegFilter`
- **Types**: `EDLAction`, `EDLCutEntry`, `FfmpegFilterResult`, `PackageMeta`, `TextVideoEditPlan`, `TimeRange`, `TranscriptEditRequest`, `WordToken`

```ts
import { getPackageMeta, diffTranscriptToEDL, generateFfmpegFilter } from '@workspace/text-video-edit';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_text_video_edit.py` |
| **Demo Run** | `python Preview/run_text_video_edit.py --demo` |
| **JSON Demo** | `python Preview/run_text_video_edit.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
