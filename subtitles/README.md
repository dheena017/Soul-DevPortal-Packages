# @workspace/subtitles — Subtitles & Transcription

> **Domain**: 1. Video & Film · **Layer**: Layer 2 · **Python**: `workspace-subtitles`

Word-level ASR, VTT/SRT captions, and transcription.

## What Is @workspace/subtitles Used For?

- **SRT & WebVTT Conversion**: Parse and serialize `.srt` and `.vtt` caption files with strict timestamp validation.
- **Caption Readability Auditing**: Measure characters-per-second (CPS) and cue durations to flag captions that are too fast or too brief.
- **Karaoke & Word-Level Grouping**: Group Whisper/WhisperX word timestamps into balanced subtitle cues constrained by max characters and duration.
- **Remotion Caption Sync**: Feed structured `SubtitleCue` arrays directly into `@remotion/captions` overlays.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@remotion/captions`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `faster-whisper`, `whisperx`, `pysubs2`

## Python Exports (`subtitles.external`)

- `ConvertSubtitleRequest`
- `ConvertSubtitleResponse`
- `KaraokeGroupRequest`
- `ReadabilityIssue`
- `ReadabilityReport`
- `SubtitleCue`
- `WordTimestamp`
- `check_readability`
- `group_karaoke_words`
- `parse_srt`
- `parse_vtt`
- `router`
- `serialize_srt`
- `serialize_vtt`

## FastAPI Routes

- `POST /api/subtitles/convert` -> `ConvertSubtitleResponse` — Parse SRT/WebVTT subtitles and serialize to the target format.
- `POST /api/subtitles/check-readability` -> `ReadabilityReport` — Evaluate CPS reading speed and cue durations.
- `POST /api/subtitles/group-words` -> `List[SubtitleCue]` — Group word-level timestamps into subtitle cues.

## TypeScript Exports (`@workspace/subtitles`)

**Functions:**
- `getPackageMeta()`
- `computeCueCps(cue)`
- `convertSubtitles(req, baseUrl?)`
- `checkReadability(cues, baseUrl?)`
- `groupKaraokeWords(req, baseUrl?)`

**Types:**
- `PackageMeta`
- `SubtitleFormat`
- `WordTimestamp`
- `SubtitleCue`
- `ReadabilityIssue`
- `ReadabilityReport`
- `ConvertSubtitleRequest`
- `ConvertSubtitleResponse`
- `KaraokeGroupRequest`

## Quick Start

```ts
import { getPackageMeta, computeCueCps } from '@workspace/subtitles';
```

```python
from subtitles.external import router, parse_srt, parse_vtt, check_readability, group_karaoke_words
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_subtitles.py` |
| **Demo Run** | `python Preview/run_subtitles.py --demo` |
| **JSON Demo** | `python Preview/run_subtitles.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
