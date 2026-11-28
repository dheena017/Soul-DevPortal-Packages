# `@workspace/audio-cleanup` (Audio Cleanup & Noise Reduction)

> **Domain**: 3. Audio & Music · **Layer**: Layer 2 · **Python**: `workspace-audio-cleanup`

RNNoise WASM suppression, DeepFilterNet vocal cleanup planning, pure-Python DSP PCM cleanup, and SQLite WAL job logging.

## What Is @workspace/audio-cleanup Used For?
`@workspace/audio-cleanup` removes background noise, hum, and sibilance from speech recordings while tracking cleanup quality:
1. **Noise Floor & SNR Diagnostics**: Estimates noise floor dBFS, speech RMS, SNR, DC offset, and clipping from RMS frame histories or raw mono float PCM.
2. **Adaptive Cleanup Profile Recommendation**: Automatically selects and tunes profiles (`podcast_voice`, `studio_dialogue`, `field_recording`, `aggressive_denoise`, `broadcast_stream`, `voice_memo`) based on measured SNR and latency constraints.
3. **Multi-Stage Denoise Pipeline Planning**: Builds ordered high-pass, de-hum notch, RNNoise pre-pass, DeepFilterNet, de-esser, and loudnorm filter pipelines.
4. **PCM Processing & SQLite WAL Audit Trail**: Cleans mono float PCM samples and logs before/after SNR gains to a SQLite WAL job store.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@sapphi-red/web-noise-suppressor`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `deepfilternet`, `noisereduce`, `pedalboard`
- **Local / Open-Weight Models**: DeepFilterNet

## Python Exports (`external`)

```python
from external import (
    AudioCleanupHealthStatus,
    AudioMetrics,
    CleanupConfig,
    CleanupJobRecord,
    CleanupJobStore,
    CleanupPipelinePlan,
    CleanupProfile,
    CleanupRecommendation,
    CleanupStage,
    NoiseFloorEstimate,
    PcmProcessRequest,
    PcmProcessResult,
    analyze_pcm_samples,
    build_cleanup_pipeline,
    estimate_noise_floor,
    get_default_job_store,
    get_health,
    list_cleanup_profiles,
    process_pcm_samples,
    recommend_cleanup_config,
    router,
)
```

## FastAPI Routes (`/api/audio-cleanup`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/audio-cleanup/health` | Report service health and SQLite WAL storage status |
| `GET` | `/api/audio-cleanup/profiles` | List built-in vocal cleanup profiles (`Dict[str, CleanupConfig]`) |
| `POST` | `/api/audio-cleanup/analyze-noise` | Estimate noise floor, SNR, and recommended cleanup profile (`NoiseFloorEstimate`) |
| `POST` | `/api/audio-cleanup/recommend` | Return a tuned `CleanupConfig` + `CleanupPipelinePlan` for measured RMS frames |
| `POST` | `/api/audio-cleanup/pipeline/plan` | Build an ordered HPF + Notch + RNNoise + DeepFilterNet + De-esser + Loudnorm pipeline |
| `POST` | `/api/audio-cleanup/analyze-pcm` | Measure RMS, peak, DC offset, clipping, and SNR on mono float PCM (`AudioMetrics`) |
| `POST` | `/api/audio-cleanup/process` | Clean mono float PCM samples and record the job in SQLite WAL (`PcmProcessResult`) |
| `GET` | `/api/audio-cleanup/jobs` | List recent audio cleanup runs (`List[CleanupJobRecord]`) |

## TypeScript Exports (`@workspace/audio-cleanup`)

```ts
import {
  getPackageMeta,
  calculateSnrDb,
  computeRmsDbfs,
  linearToDbfs,
  dbfsToLinear,
  createAudioCleanupClient,
} from '@workspace/audio-cleanup';
```

- **Functions**: `getPackageMeta()`, `calculateSnrDb(speechRmsDb, noiseFloorDb)`, `computeRmsDbfs(samples)`, `linearToDbfs(amplitude)`, `dbfsToLinear(db)`, `createAudioCleanupClient(baseUrl?)`
- **Types**: `AudioCleanupHealthStatus`, `AudioMetrics`, `CleanupConfig`, `CleanupJobRecord`, `CleanupPipelinePlan`, `CleanupProfile`, `CleanupRecommendation`, `CleanupStage`, `NoiseFloorEstimate`, `PcmProcessRequest`, `PcmProcessResult`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audio_cleanup.py` |
| **Demo Run** | `python Preview/run_audio_cleanup.py --demo` |
| **JSON Demo** | `python Preview/run_audio_cleanup.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
