# @workspace/ai-avatars — AI Avatars & Lip-Sync

> **Domain**: 6. Generative AI & Avatars · **Layer**: Layer 2 · **Python**: `workspace-ai-avatars`

3D/VRM talking avatars with MuseTalk, LatentSync, SadTalker, Wav2Lip, HeyGen & Synthesia.

## What Is @workspace/ai-avatars Used For?
`@workspace/ai-avatars` powers talking-head and 3D VRM character animation workflows:
1. **Lip-Sync & Avatar Model Selection**: Recommends local (MuseTalk, LatentSync, SadTalker, Wav2Lip) or cloud (HeyGen, Synthesia) engines based on VRAM, face resolution, and full head-pose requirements.
2. **Real-Time 3D VRM Expression Tracks**: Generates `@pixiv/three-vrm` blendshape keyframes (`aa`, `ee`, `ih`, `oh`, `ou`, `blink`, and emotion tags) synchronized to script timing.
3. **Viseme & Blink Choreography**: Produces timed viseme cues, natural blink frame indices, and head-pose amplitudes for 2D/3D avatar renderers, paired with `sampleVisemeAtTime()` for `requestAnimationFrame` playback.
4. **End-to-End Render Planning**: Validates source portrait dimensions and audio duration before launching GPU lip-sync jobs.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@pixiv/three-vrm`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `httpx`, `torch`
- **Local / Open-Weight Models**: MuseTalk, LatentSync, SadTalker, Wav2Lip
- **Cloud APIs**: HeyGen API, Synthesia

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `generate_viseme_cues`, `generate_vrm_expression_track`, `get_avatar_model`, `get_health`, `list_avatar_models`, `plan_avatar_render`, `recommend_avatar_model`, `router`
- **Models / Types**: `AvatarEngineTarget`, `AvatarHealthStatus`, `AvatarModelRecommendation`, `AvatarModelRecommendationRequest`, `AvatarRenderPlan`, `AvatarRenderPlanRequest`, `EmotionTag`, `LipSyncModelSpec`, `VisemeCue`, `VrmExpressionTrack`, `VrmKeyframe`, `VrmTrackRequest`

```python
from external import (
    router,
    list_avatar_models,
    recommend_avatar_model,
    plan_avatar_render,
    generate_viseme_cues,
    generate_vrm_expression_track,
)
```

## FastAPI Routes (`/api/ai-avatars`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/ai-avatars/health` | Report ai-avatars service status and registered model count. |
| `GET` | `/api/ai-avatars/models` | List registered lip-sync and avatar models (optional `target` query). |
| `POST` | `/api/ai-avatars/recommend` | Recommend the best-fit lip-sync model for VRAM, resolution, and duration constraints. |
| `POST` | `/api/ai-avatars/plan-lipsync` | Generate a timed viseme, blink, and head-pose render plan. |
| `POST` | `/api/ai-avatars/visemes` | Extract timed viseme cues for a script and duration (`script_text`, `duration_ms`). |
| `POST` | `/api/ai-avatars/vrm-tracks` | Generate `@pixiv/three-vrm` expression keyframes (`aa`, `ee`, `ih`, `oh`, `ou`, `blink`, emotion). |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `getAiAvatarsHealth`, `listAvatarModels`, `recommendAvatarModel`, `planAvatarLipSync`, `extractVisemes`, `generateVrmTracks`, `sampleVisemeAtTime`, `createAiAvatarsClient`
- **Types**: `AiAvatarsClient`, `AvatarEngineTarget`, `AvatarHealthStatus`, `AvatarModelRecommendation`, `AvatarModelRecommendationRequest`, `AvatarRenderPlan`, `AvatarRenderPlanRequest`, `EmotionTag`, `LipSyncModelSpec`, `PackageMeta`, `VisemeCue`, `VrmExpressionTrack`, `VrmKeyframe`, `VrmTrackRequest`

```ts
import {
  createAiAvatarsClient,
  sampleVisemeAtTime,
} from '@workspace/ai-avatars';

const client = createAiAvatarsClient('http://localhost:8000');
const rec = await client.recommendModel({ available_vram_gb: 8, requires_full_head_pose: false });
const vrm = await client.generateVrmTracks({ script_text: 'Hello world!', duration_ms: 2000, emotion: 'happy' });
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
| **Script Run (Interactive)** | `python Preview/run_ai_avatars.py` |
| **Demo Run** | `python Preview/run_ai_avatars.py --demo` |
| **JSON Demo** | `python Preview/run_ai_avatars.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
