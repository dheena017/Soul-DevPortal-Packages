# `@workspace/audio-analyzer` (Audio Analysis)

> **Domain**: 3. Audio & Music · **Layer**: Layer 2 · **Python**: `workspace-audio-analyzer`

Meyda spectral features, Librosa/Essentia/Aubio beat & pitch analysis.

## What Is @workspace/audio-analyzer Used For?
`@workspace/audio-analyzer` extracts musical rhythm, harmony, and spectral characteristics from audio:
1. **Tempo & Beat Grid Estimation**: Estimates BPM, beat intervals, confidence, and beat timestamps from detected onset times.
2. **Musical Key & Camelot Wheel Detection**: Classifies major/minor musical keys and Camelot wheel codes from 12-bin chromagrams for DJ harmonic mixing.
3. **Spectral Feature Summarization**: Computes spectral centroid, 85% rolloff, spectral flatness, and peak frequency from FFT spectrum bins, plus client-side Hz-to-MIDI conversion.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `wavesurfer.js`, `meyda`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `librosa`, `essentia`, `aubio`, `scipy`

## Python Exports (`external`)

```python
from external import (
    BeatAnalysisRequest,
    BeatGridResult,
    KeyAnalysisRequest,
    KeyEstimateResult,
    SpectralSummary,
    SpectrumBin,
    estimate_musical_key,
    estimate_tempo_and_beats,
    router,
    summarize_spectrum,
)
```

## FastAPI Routes (`/api/audio-analyzer`)

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/audio-analyzer/analyze/beats` | Estimate BPM and synthesize a beat grid from onset timestamps (`BeatGridResult`) |
| `POST` | `/api/audio-analyzer/analyze/key` | Estimate musical key and Camelot wheel code from a 12-bin chromagram (`KeyEstimateResult`) |
| `POST` | `/api/audio-analyzer/analyze/spectrum` | Compute spectral centroid, 85% rolloff, flatness, and peak frequency (`SpectralSummary`) |

## TypeScript Exports (`@workspace/audio-analyzer`)

```ts
import {
  getPackageMeta,
  hzToMidi,
  createAudioAnalyzerClient,
} from '@workspace/audio-analyzer';
```

- **Functions**: `getPackageMeta()`, `hzToMidi(freqHz)`, `createAudioAnalyzerClient(baseUrl?)`
- **Types**: `BeatAnalysisRequest`, `BeatGridResult`, `KeyEstimateResult`, `SpectrumBin`, `SpectralSummary`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audio_analyzer.py` |
| **Demo Run** | `python Preview/run_audio_analyzer.py --demo` |
| **JSON Demo** | `python Preview/run_audio_analyzer.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
