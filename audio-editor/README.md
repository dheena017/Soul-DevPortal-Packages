# `@workspace/audio-editor` (Audio Editing)

> **Domain**: 3. Audio & Music · **Layer**: Layer 2 · **Python**: `workspace-audio-editor`

Waveform editing, Pedalboard DSP effects, and SoundFile I/O.

## What Is @workspace/audio-editor Used For?
`@workspace/audio-editor` provides non-destructive audio editing, DSP chain compilation, and waveform analysis for browser and backend studio apps:
1. **Waveform Visualization & Clipping Inspection**: Downsamples raw PCM samples into min/max/RMS buckets with dBFS and clipped-sample counts for `wavesurfer.js` timelines.
2. **Non-Destructive Trim, Fade & Silence Removal**: Validates trim/fade regions and detects silent spans to automatically derive keep regions for voiceovers and podcasts.
3. **FFmpeg & Pedalboard DSP Chain Compilation**: Compiles ordered DSP nodes (gain, EQ, compressor, limiter, noise gate, normalize, reverb, delay) into FFmpeg `-af`/`filter_complex` commands and Pedalboard stages.
4. **One-Click Mastering Presets**: Ships built-in `vocal_warmth`, `radio_punch`, `podcast_clean`, and `lofi_warm` effect chains.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `wavesurfer.js`, `@wavesurfer/react`, `tone`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `pedalboard`, `soundfile`

## Python Exports (`external`)

```python
from external import (
    DSPNode,
    EFFECT_PRESETS,
    EditGraphPlan,
    EditGraphRequest,
    EffectType,
    RegionSelection,
    RegionValidationResult,
    SilenceDetectRequest,
    SilenceDetectResult,
    WaveformPeaksRequest,
    WaveformPeaksResult,
    compile_dsp_chain,
    compute_waveform_peaks,
    detect_silence_regions,
    plan_edit_graph,
    router,
    validate_regions,
)
```

## FastAPI Routes (`/api/audio-editor`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/audio-editor/effects/presets` | Return built-in Pedalboard/FFmpeg DSP effect chain presets (`vocal_warmth`, `radio_punch`, `podcast_clean`, `lofi_warm`) |
| `POST` | `/api/audio-editor/regions/validate` | Validate waveform trim/fade regions (`RegionValidationResult`) |
| `POST` | `/api/audio-editor/graph/compile` | Compile an edit graph (regions + DSP chain) into FFmpeg `-af`/`filter_complex`, CLI args, and Pedalboard stages |
| `POST` | `/api/audio-editor/waveform/peaks` | Downsample PCM samples into min/max/RMS buckets with dBFS and clipping stats |
| `POST` | `/api/audio-editor/silence/detect` | Detect silent spans below a dB threshold and derive non-silent keep regions |

## TypeScript Exports (`@workspace/audio-editor`)

```ts
import {
  getPackageMeta,
  formatTimecode,
  createAudioEditorClient,
} from '@workspace/audio-editor';
```

- **Functions**: `getPackageMeta()`, `formatTimecode(seconds)`, `createAudioEditorClient(baseUrl?)` (`getPresets`, `validateRegions`, `compileGraph`, `computeWaveformPeaks`, `detectSilence`)
- **Types**: `EffectType`, `DSPNode`, `RegionSelection`, `EditGraphRequest`, `RegionValidationResult`, `EditGraphPlan`, `WaveformPeaksRequest`, `WaveformPeaksResult`, `SilenceDetectRequest`, `SilenceDetectResult`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audio_editor.py` |
| **Demo Run** | `python Preview/run_audio_editor.py --demo` |
| **JSON Demo** | `python Preview/run_audio_editor.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
