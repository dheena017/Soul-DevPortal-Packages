# @workspace/ai-3d — Text & Image-to-3D

> **Domain**: 6. Generative AI & Avatars · **Layer**: Layer 2 · **Python**: `workspace-ai-3d`

Convert text prompts and concept art / product photos into production-ready `.glb`, `.usdz`, `.obj`, or `.fbx` 3D meshes using local open-weight models (`TripoSR`, `Hunyuan3D`, `Trellis`) or cloud APIs (`Meshy`, `fal.ai`), with automated polycount/VRAM budgeting, 3-tier LOD planning, and SQLite WAL job tracking.

## What Is `@workspace/ai-3d` Used For?
- **E-Commerce & Product 3D**: Turn product photos into `.glb`/`.usdz` models for React Three Fiber (`useGLTF`) and AR Quick Look.
- **Game & Spatial Props**: Generate watertight, PBR-textured props from text prompts with automatic 3D topology prompt enhancement.
- **Model Selection & VRAM Guardrails**: Automatically pick the right local GPU model (`TripoSR` 6GB, `Trellis` 12GB, `Hunyuan3D` 16GB) or cloud API (`Meshy`, `fal.ai`).
- **Web/Mobile Optimization**: Enforce triangle/VRAM budgets (`25k` mobile, `50k` web, `250k` desktop) and generate Draco-compressed `LOD0`/`LOD1`/`LOD2` plans.
- **Async Job Queueing**: Persist 3D generation job states (`queued` → `generating` → `remeshing` → `completed`) in SQLite WAL.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@react-three/fiber`, `@react-three/drei`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `trimesh`, `fal-client`
- **Local / Open-Weight Models**: TripoSR, Hunyuan3D, Trellis
- **Cloud APIs**: Meshy, fal.ai

## Python Exports (`external/__init__.py`)

- **Functions & Store**: `list_3d_models`, `recommend_3d_model`, `enhance_3d_prompt`, `analyze_mesh_budget`, `plan_3d_generation`, `plan_lod_pipeline`, `Job3DStore`, `router`
- **Models / Types**: `Generation3DPlan`, `Generation3DRequest`, `Job3DRecord`, `Job3DStatus`, `LODLevelSpec`, `LODPipelinePlan`, `MeshBudgetReport`, `MeshFormat`, `MeshStatsRequest`, `MeshTargetPlatform`, `Model3DSpec`, `Recommend3DRequest`, `Recommend3DResult`

```python
from ai_3d.external import (
    Job3DStore,
    analyze_mesh_budget,
    enhance_3d_prompt,
    list_3d_models,
    plan_3d_generation,
    plan_lod_pipeline,
    recommend_3d_model,
    router,
)
```

## FastAPI Routes (`/api/ai-3d`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/ai-3d/models` | List registered local and cloud 3D generation models (`local_only` filter). |
| `POST` | `/api/ai-3d/recommend` | Recommend the best local or cloud 3D model for VRAM, PBR, and inputs. |
| `GET` | `/api/ai-3d/enhance-prompt` | Enrich a raw prompt with 3D topology & PBR descriptors. |
| `POST` | `/api/ai-3d/analyze-mesh` | Analyze mesh polycount, texture VRAM, and platform budget compliance. |
| `POST` | `/api/ai-3d/validate-generation` | Validate a 3D generation request and estimate runtime/VRAM. |
| `GET` | `/api/ai-3d/lod-plan` | Build a 3-tier `LOD0`/`LOD1`/`LOD2` + Draco compression plan. |
| `POST` | `/api/ai-3d/jobs` | Queue a new 3D mesh generation job in SQLite WAL. |
| `GET` | `/api/ai-3d/jobs` | List recent 3D mesh generation jobs. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `list3DModels`, `recommend3DModel`, `analyzeMeshBudget`, `validateGeneration3D`, `planLODPipeline`, `create3DJob`, `list3DJobs`

```ts
import {
  list3DModels,
  recommend3DModel,
  analyzeMeshBudget,
  validateGeneration3D,
  planLODPipeline,
  create3DJob,
} from '@workspace/ai-3d';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_3d.py` |
| **Demo Run** | `python Preview/run_ai_3d.py --demo` |
| **JSON Demo** | `python Preview/run_ai_3d.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
