# @workspace/ai-rigging — Character Creator & Auto-Rigging

> **Domain**: 6. Generative AI & Avatars · **Layer**: Layer 2 · **Python**: `workspace-ai-rigging`

VRM/Rive character rigging with UniRig, MediaPipe & Blender Python (`bpy`).

## What Is @workspace/ai-rigging Used For?
`@workspace/ai-rigging` provides the shared backend engine, REST API, and typed React/TypeScript client for character rigging pipelines across Soul DevPortal apps:
1. **Model & Preset Registry**: Exposes UniRig (3D neural auto-rigging) and MediaPipe (real-time 33-landmark pose/face/hand tracking), plus VRM 1.0 facial expression and Rive 2D IK presets.
2. **Skeleton Validation**: Checks 17-joint canonical humanoid hierarchy, missing joints, joint confidence, zero-length bones, and bilateral L/R limb symmetry.
3. **Cross-Format Retargeting**: Converts joint names and hierarchies between `canonical`, `mediapipe`, `vrm`, and `mixamo` (synthesizing missing torso anchors like `hips`, `spine`, `chest`, `neck` from MediaPipe landmarks).
4. **Rest-Pose Normalization**: Centers X/Z on `hips`, grounds the lowest ankle/foot to `y = 0`, uniformly scales to a target height (e.g. `1.7m`), and detects `t_pose` vs `a_pose` vs `custom`.
5. **Blender Python (`bpy`) Export**: Generates a runnable Blender script to construct the `Armature`, place `edit_bones`, wire parent-child links, and optionally bind a mesh with automatic weights.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@pixiv/three-vrm`, `@rive-app/react-canvas`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `bpy`, `mediapipe`
- **Local / Open-Weight Models**: UniRig, MediaPipe

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `generate_blender_rig_script`, `get_humanoid_topology`, `get_skeleton_mappings`, `list_rig_presets`, `list_rigging_models`, `normalize_skeleton`, `retarget_skeleton`, `validate_skeleton`, `router`
- **Models / Types**: `BlenderRigScriptRequest`, `BlenderRigScriptResult`, `BoneSegment`, `Joint3D`, `PoseType`, `RetargetRequest`, `RetargetResult`, `RigPreset`, `RiggingModelSpec`, `SkeletonFormat`, `SkeletonNormalizeRequest`, `SkeletonNormalizeResult`, `SkeletonValidationRequest`, `SkeletonValidationResult`

```python
from ai_rigging.external import (
    router,
    list_rigging_models,
    get_humanoid_topology,
    validate_skeleton,
    retarget_skeleton,
    normalize_skeleton,
    generate_blender_rig_script,
)
```

## FastAPI Routes (`/api/ai-rigging`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/ai-rigging/models` | List registered auto-rigging and pose models. |
| `GET` | `/api/ai-rigging/topology` | Return canonical humanoid joint parent-child topology. |
| `GET` | `/api/ai-rigging/mappings` | Return supported joint-name mappings (`canonical`, `mediapipe`, `vrm`, `mixamo`). |
| `GET` | `/api/ai-rigging/presets` | List VRM 1.0 facial expression and Rive 2D IK rig presets. |
| `POST` | `/api/ai-rigging/validate-skeleton` | Validate 3D joint hierarchy, bone lengths, and bilateral symmetry. |
| `POST` | `/api/ai-rigging/retarget` | Retarget joints between `mediapipe`, `vrm`, `mixamo`, and `canonical`. |
| `POST` | `/api/ai-rigging/normalize` | Ground, center, scale skeleton to target height, and detect T/A-pose. |
| `POST` | `/api/ai-rigging/blender-script` | Generate a runnable Blender Python (`bpy`) armature & skinning script. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `generateBlenderRigScript`, `getHumanoidTopology`, `getPackageMeta`, `getSkeletonMappings`, `listRigPresets`, `listRiggingModels`, `normalizeRigSkeleton`, `retargetRigSkeleton`, `validateRigSkeleton`
- **Types**: `BlenderRigScriptRequest`, `BlenderRigScriptResult`, `BoneSegment`, `Joint3D`, `PackageMeta`, `PoseType`, `RetargetRequest`, `RetargetResult`, `RiggingModelSpec`, `RigPreset`, `SkeletonFormat`, `SkeletonNormalizeRequest`, `SkeletonNormalizeResult`, `SkeletonValidationRequest`, `SkeletonValidationResult`

```ts
import {
  getPackageMeta,
  listRiggingModels,
  validateRigSkeleton,
  retargetRigSkeleton,
  normalizeRigSkeleton,
  generateBlenderRigScript,
} from '@workspace/ai-rigging';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_rigging.py` |
| **Demo Run** | `python Preview/run_ai_rigging.py --demo` |
| **JSON Demo** | `python Preview/run_ai_rigging.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
