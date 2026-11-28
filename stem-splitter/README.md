# `@workspace/stem-splitter` (Stem Separation)

> **Domain**: 3. Audio & Music · **Layer**: Layer 2 · **Python**: `workspace-stem-splitter`

Multi-track mute/solo player and Demucs/UVR stem isolation.

## What Is @workspace/stem-splitter Used For?
`@workspace/stem-splitter` powers AI source separation and multi-stem mixing workflows:
1. **Model & Stem Capability Discovery**: Exposes supported Demucs and UVR/MDX-Net models (`htdemucs`, `htdemucs_ft`, `htdemucs_6s`, `mdx_extra`) and their extractable stems (`vocals`, `drums`, `bass`, `other`, `guitar`, `piano`).
2. **Chunked Separation Job Planning**: Computes VRAM estimates, chunk counts, output file paths, and CLI arguments for long audio tracks.
3. **Multi-Track Mute/Solo Mixdown**: Resolves active stems from mute/solo states and compiles per-stem gain/pan settings into an FFmpeg `amix` `filter_complex` graph.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `wavesurfer.js`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `demucs`, `audio-separator`
- **Local / Open-Weight Models**: Demucs, UVR / MDX-Net

## Python Exports (`external`)

```python
from external import (
    MixdownPlan,
    SeparationModel,
    SeparationPlan,
    SeparationRequest,
    StemMixChannel,
    StemName,
    compile_stem_mixdown,
    list_model_capabilities,
    plan_separation,
    router,
)
```

## FastAPI Routes (`/api/stem-splitter`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/stem-splitter/models` | List supported stem separation models and their available stems (`Dict[str, List[str]]`) |
| `POST` | `/api/stem-splitter/separate/plan` | Plan a Demucs/UVR stem separation job (`SeparationPlan`) |
| `POST` | `/api/stem-splitter/mixdown/compile` | Compile mute/solo stem channels into an FFmpeg `amix` `filter_complex` string (`MixdownPlan`) |

## TypeScript Exports (`@workspace/stem-splitter`)

```ts
import {
  getPackageMeta,
  resolveActiveStems,
  createStemSplitterClient,
} from '@workspace/stem-splitter';
```

- **Functions**: `getPackageMeta()`, `resolveActiveStems(channels)`, `createStemSplitterClient(baseUrl?)`
- **Types**: `SeparationModel`, `StemName`, `SeparationRequest`, `SeparationPlan`, `StemMixChannel`, `MixdownPlan`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_stem_splitter.py` |
| **Demo Run** | `python Preview/run_stem_splitter.py --demo` |
| **JSON Demo** | `python Preview/run_stem_splitter.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
