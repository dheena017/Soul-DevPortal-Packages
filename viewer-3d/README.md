# `@workspace/viewer-3d` (3D Asset Viewing & Conversion)

> **Domain**: 4. 3D & Spatial · **Layer**: Layer 2 · **Python**: `workspace-viewer-3d`

GLTF/GLB viewer and Trimesh/Assimp/pygltflib mesh conversion.

## What Is @workspace/viewer-3d Used For?
`@workspace/viewer-3d` prepares 3D assets for web viewing, AR Quick Look, and progressive streaming:
1. **3D Format Capability Matrix**: Lists PBR material, animation, Draco compression, web-native, and AR Quick Look support across `glb`, `gltf`, `obj`, `usdz`, `fbx`, `stl`, and `ply`.
2. **Mesh Conversion Planning**: Plans format conversion pipelines with optional Draco compression and texture embedding while flagging lossy conversion warnings.
3. **Progressive LOD Decimation**: Generates multi-level-of-detail (LOD) triangle/vertex targets and estimated GLB sizes for fast web 3D streaming.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@google/model-viewer`, `@react-three/drei`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `trimesh`, `pyassimp`, `pygltflib`

## Python Exports (`external`)

```python
from external import (
    ConversionPlan,
    ConversionRequest,
    FormatCapability,
    LODLevel,
    LODPlanResult,
    MeshFormat,
    MeshStats,
    list_format_capabilities,
    plan_format_conversion,
    plan_lod_chain,
    router,
)
```

## FastAPI Routes (`/api/viewer-3d`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/viewer-3d/formats` | List supported 3D mesh formats and their capabilities (`List[FormatCapability]`) |
| `POST` | `/api/viewer-3d/convert/plan` | Plan a 3D mesh format conversion and report any lossy warnings (`ConversionPlan`) |
| `POST` | `/api/viewer-3d/lod/plan` | Generate a progressive LOD decimation chain for web 3D streaming (`LODPlanResult`) |

## TypeScript Exports (`@workspace/viewer-3d`)

```ts
import {
  getPackageMeta,
  createViewer3dClient,
} from '@workspace/viewer-3d';
```

- **Functions**: `getPackageMeta()`, `createViewer3dClient(baseUrl?)`
- **Types**: `MeshFormat`, `FormatCapability`, `ConversionRequest`, `ConversionPlan`, `MeshStats`, `LODLevel`, `LODPlanResult`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_viewer_3d.py` |
| **Demo Run** | `python Preview/run_viewer_3d.py --demo` |
| **JSON Demo** | `python Preview/run_viewer_3d.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
