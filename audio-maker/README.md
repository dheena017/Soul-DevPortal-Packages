# `@workspace/audio-maker` (Audio Creating (TTS & Music))

> **Domain**: 3. Audio & Music · **Layer**: Layer 2 · **Python**: `workspace-audio-maker`

Web Audio synthesis, neural TTS voice cloning, and AI music/SFX.

## What Is @workspace/audio-maker Used For?
`@workspace/audio-maker` powers speech, dialogue, music, and SFX generation pipelines across Soul DevPortal apps:
1. **Local Engine Catalog & Recommender**: Exposes Kokoro 82M, Fish Audio Drama 3, Breeze TTS 2, Chatterbox, ACE-Step 1.5, and Meta MusicGen Large with VRAM/feature-based engine selection.
2. **SSML & Duration Estimation**: Validates `<speak>` SSML tags (`<break>`, `<prosody>`, `<emphasis>`, etc.) and computes speech + pause duration.
3. **Chunked TTS & Multi-Speaker Dialogue Planning**: Splits long scripts into sentence-bounded chunks and builds timed multi-speaker timelines (`start_sec`, `end_sec`) for podcasts, NPCs, or character scenes.
4. **Music & Tone.js Web Audio SFX Presets**: Plans sliding-window music generation jobs and provides ADSR/filter synthesizer patches for `@workspace/audio-maker` frontends using `tone`.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `tone`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `kokoro`, `chatterbox-tts`, `edge-tts`, `audiocraft`
- **Local / Open-Weight Models**: Kokoro 82M, Fish Audio Drama 3, Breeze TTS 2, ACE-Step 1.5, Meta MusicGen Large

## Python Exports (`external`)

```python
from external import (
    DialogueLine,
    DialoguePlanRequest,
    DialoguePlanResult,
    DialogueSegment,
    EngineRecommendRequest,
    EngineRecommendResult,
    EngineSpec,
    MusicEngine,
    MusicRequest,
    SSMLValidationResult,
    SfxPreset,
    SynthesisJobPlan,
    TTSEngine,
    TTSRequest,
    VoicePreset,
    list_engine_specs,
    list_sfx_presets,
    list_voice_presets,
    plan_dialogue_job,
    plan_music_job,
    plan_tts_job,
    recommend_engine,
    router,
    validate_ssml_or_text,
)
```

## FastAPI Routes (`/api/audio-maker`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/audio-maker/models` | List supported local TTS and music generation engines (`List[EngineSpec]`) |
| `GET` | `/api/audio-maker/voices` | List built-in TTS voice presets (`?engine=&language=`) |
| `GET` | `/api/audio-maker/sfx-presets` | List Tone.js / Web Audio synthesizer SFX presets |
| `POST` | `/api/audio-maker/tts/validate` | Validate SSML or plain text and estimate speech duration (`SSMLValidationResult`) |
| `POST` | `/api/audio-maker/tts/plan` | Create a chunked TTS synthesis execution plan (`SynthesisJobPlan`) |
| `POST` | `/api/audio-maker/tts/dialogue-plan` | Create a timed multi-speaker dialogue synthesis timeline (`DialoguePlanResult`) |
| `POST` | `/api/audio-maker/music/plan` | Create a music/SFX generation execution plan (`SynthesisJobPlan`) |
| `POST` | `/api/audio-maker/recommend` | Recommend the best local engine for VRAM and feature constraints |

## TypeScript Exports (`@workspace/audio-maker`)

```ts
import {
  getPackageMeta,
  estimateSpeechDurationSec,
  createAudioMakerClient,
} from '@workspace/audio-maker';
```

- **Functions**: `getPackageMeta()`, `estimateSpeechDurationSec(text, speed?)`, `createAudioMakerClient(baseUrl?)`
- **Client Methods**: `listModels()`, `listVoices(engine?, language?)`, `listSfxPresets()`, `validateTts()`, `planTts()`, `planDialogue()`, `planMusic()`, `recommendEngine()`
- **Types**: `TTSEngine`, `MusicEngine`, `TTSRequest`, `MusicRequest`, `SSMLValidationResult`, `EngineSpec`, `SynthesisJobPlan`, `VoicePreset`, `DialogueLine`, `DialoguePlanRequest`, `DialogueSegment`, `DialoguePlanResult`, `SfxPreset`, `EngineRecommendRequest`, `EngineRecommendResult`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audio_maker.py` |
| **Demo Run** | `python Preview/run_audio_maker.py --demo` |
| **JSON Demo** | `python Preview/run_audio_maker.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
