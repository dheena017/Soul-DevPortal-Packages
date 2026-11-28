# @workspace/ai-local — Local AI Inference

> **Domain**: 0. Core AI Orchestration · **Layer**: Layer 1 · **Python**: `workspace-ai-local`

Open-weight model runner for local CUDA/MPS/ONNX GPUs and browser WebGPU/WASM.

## What Is @workspace/ai-local Used For?

- **Zero-Cloud Local LLM & Embeddings**: Run open-weight text generation (`qwen2.5-3b-instruct`) and RAG embeddings (`bge-small-en-v1.5`, `all-minilm-l6-v2-webgpu`) on local hardware or in the browser without external API keys.
- **Hardware & VRAM Fit Verification**: Probe CUDA, Apple MPS, ONNX Runtime providers, and browser WebGPU/WASM support, and verify whether a model fits within available GPU VRAM before loading.
- **Local Diffusion & Speech-to-Text**: Manage local image generation (`sdxl-turbo-local`) and Whisper ONNX transcription (`whisper-small-onnx`) pipelines behind a unified FastAPI router.
- **Deterministic CI/CD Dry-Run Testing**: Execute full inference workflows with `dry_run=True` when heavy ML weights or GPUs are absent.

## Purpose

`@workspace/ai-local` provides the local (zero-cloud) AI execution layer for Soul-DevPortal:
- **Hardware & Runtime Probing**: Detects PyTorch, CUDA GPUs (with VRAM & compute capability), Apple MPS, ONNX Runtime execution providers, and browser WebGPU/WASM support, and recommends the best local backend.
- **Model Registry & Lifecycle**: Tracks open-weight local models (LLMs, embeddings, diffusion, ASR) with hardware requirements, filtering by task/backend, and load/unload state management.
- **Unified Local Inference & Telemetry**: Exposes a consistent `/api/ai-local/infer` execution path (with deterministic `dry_run` simulation when heavy ML weights aren't installed) and tracks latency/request stats.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@huggingface/transformers`, WebGPU/WASM probing
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `diffusers`, `transformers`, `torch`, `onnxruntime-gpu`

## Python Exports (`ai_local.external`)

- `CapabilityReport`, `RuntimeProbeResult`, `DeviceInfo`
- `ModelSpec`, `ModelRegistryEntry`, `ModelRegistry`, `default_registry`
- `InferenceRequest`, `InferenceResponse`, `InferenceStats`, `LocalInferenceRunner`, `default_runner`, `InferenceEngineNotAvailableError`
- `LoadModelRequest`, `LoadModelResponse`, `VramFitRequest`, `VramFitResult`
- `get_capabilities`, `list_local_models`, `check_vram_fit`, `probe_local_runtime`, `probe_runtime_details`, `recommend_backend`
- `router`

## FastAPI Routes (`/api/ai-local`)

- `GET /api/ai-local/health` -> `CapabilityReport` — Report package readiness and installed optional engines.
- `GET /api/ai-local/runtime` -> `RuntimeProbeResult` — Inspect CPU, CUDA/MPS GPUs, ONNX providers, and recommended backend.
- `GET /api/ai-local/models` -> `List[ModelRegistryEntry]` — List registered models (supports `?task=` and `?backend=`).
- `GET /api/ai-local/catalog` -> `List[ModelRegistryEntry]` — List local WebGPU/CUDA/ONNX runtime catalog models (supports `?task=` and `?backend=`).
- `POST /api/ai-local/vram-fit` -> `VramFitResult` — Check whether a registered model fits in available GPU VRAM.
- `POST /api/ai-local/models/register` -> `ModelRegistryEntry` — Register or update a local model spec.
- `POST /api/ai-local/models/{model_id}/load` -> `LoadModelResponse` — Mark a model loaded on a device.
- `POST /api/ai-local/models/{model_id}/unload` -> `LoadModelResponse` — Unload a model.
- `POST /api/ai-local/infer` -> `InferenceResponse` — Run local inference or dry-run simulation.
- `GET /api/ai-local/stats` -> `InferenceStats` — Return request counts, average latency, and loaded models.

## TypeScript Exports (`@workspace/ai-local`)

**Functions & Classes:**
- `getPackageMeta()`
- `probeBrowserRuntime()`
- `AiLocalClient`, `createAiLocalClient()`
- `listLocalModels(filters?, baseUrl?)`
- `checkVramFit(payload, baseUrl?)`

**Types:**
- `CapabilityResponse`, `RuntimeProbeResponse`, `BrowserRuntimeProbe`, `PackageMeta`
- `ModelSpec`, `ModelRegistryEntry`, `LoadModelResponse`
- `InferenceRequest`, `InferenceResponse`, `InferenceStats`
- `VramFitRequest`, `VramFitResult`

## Quick Start

```ts
import { getPackageMeta, probeBrowserRuntime, createAiLocalClient } from '@workspace/ai-local';

const browser = probeBrowserRuntime();
const client = createAiLocalClient();
const models = await client.listModels({ task: 'embeddings' });
```

```python
from ai_local.external import router, get_capabilities, probe_runtime_details, default_runner, InferenceRequest
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_local.py` |
| **Demo Run** | `python Preview/run_ai_local.py --demo` |
| **JSON Demo** | `python Preview/run_ai_local.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
