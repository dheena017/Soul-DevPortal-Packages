# @workspace/ai-dubbing — AI Dubbing & Voice Translation

> **Domain**: 6. Generative AI & Avatars · **Layer**: Layer 2 · **Python**: `workspace-ai-dubbing`

ASR + translation + voice-cloned dubbing track synchronization.

## What Is @workspace/ai-dubbing Used For?
`@workspace/ai-dubbing` orchestrates multilingual video dubbing and audio-track synchronization:
1. **Multi-Speaker Dubbing Plans**: Aligns translated segments to original transcript timestamps, computing speed ratios and overflow warnings per speaker.
2. **FFmpeg `atempo` & Mix Generation**: Automatically chains valid `atempo` filters (`0.5`–`2.0` per stage) and builds full `filter_complex` graphs with background audio ducking.
3. **SRT / WebVTT Subtitle Parsing & Export**: Parses speaker-tagged SRT/VTT files into `TranscriptSegment` items and exports localized SRT tracks.
4. **Pipeline Stage Registry**: Lists local and cloud ASR, translation, and voice-cloning TTS models (faster-whisper, Qwen3-ASR, Kokoro, XTTS, Chatterbox).

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `wavesurfer.js`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `faster-whisper`, `argostranslate`, `chatterbox-tts`
- **Local / Open-Weight Models**: faster-whisper, Qwen3-ASR, Kokoro 82M, XTTS, Chatterbox TTS, Argos Translate
- **Cloud APIs**: ai-router

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `build_atempo_chain`, `build_ffmpeg_mix_plan`, `export_srt`, `list_dubbing_models`, `parse_subtitles`, `plan_dubbing`, `router`
- **Models / Types**: `DubbingModelSpec`, `DubbingPlanRequest`, `DubbingPlanResult`, `DubbingSegmentPlan`, `DubbingStage`, `FfmpegMixPlan`, `FfmpegMixRequest`, `SpeakerVoiceProfile`, `SubtitleExportRequest`, `SubtitleFormat`, `SubtitleParseRequest`, `TranscriptSegment`

```python
from ai_dubbing.external import router, list_dubbing_models, plan_dubbing, build_atempo_chain, parse_subtitles, export_srt, build_ffmpeg_mix_plan
```

## FastAPI Routes (`/api/ai-dubbing`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/ai-dubbing/models` | List registered ASR, TTS, and translation models (optional `stage` query). |
| `POST` | `/api/ai-dubbing/plan` | Plan dubbing segment timing, overflow/overlap warnings, and FFmpeg atempo/mix filters. |
| `GET` | `/api/ai-dubbing/atempo-chain` | Build a valid FFmpeg `atempo` filter chain for any positive `speed_ratio`. |
| `POST` | `/api/ai-dubbing/subtitles/parse` | Parse SRT or WebVTT subtitles (including speaker tags) into `TranscriptSegment` items. |
| `POST` | `/api/ai-dubbing/subtitles/export-srt` | Export `TranscriptSegment` items to standard SRT subtitle text. |
| `POST` | `/api/ai-dubbing/ffmpeg-mix` | Build a full FFmpeg `filter_complex` and CLI command with optional background audio ducking. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `listDubbingModels`, `planDubbingJob`, `getAtempoChain`, `parseSubtitles`, `exportSrt`, `buildFfmpegMixPlan`
- **Types**: `DubbingModelSpec`, `DubbingPlanRequest`, `DubbingPlanResult`, `DubbingSegmentPlan`, `DubbingStage`, `FfmpegMixPlan`, `FfmpegMixRequest`, `PackageMeta`, `SpeakerVoiceProfile`, `SubtitleExportRequest`, `SubtitleFormat`, `SubtitleParseRequest`, `TranscriptSegment`

```ts
import { getPackageMeta, listDubbingModels, planDubbingJob, parseSubtitles, buildFfmpegMixPlan } from '@workspace/ai-dubbing';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
npx tsc --noEmit
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_dubbing.py` |
| **Demo Run** | `python Preview/run_ai_dubbing.py --demo` |
| **JSON Demo** | `python Preview/run_ai_dubbing.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
