# `@workspace/live-stream` (Live Streaming & WebRTC)

> **Domain**: 5. Publishing, Live & Management · **Layer**: Layer 2 · **Python**: `workspace-live-stream`

LiveKit WebRTC rooms, HLS/DASH playback, and RTMP/HLS push.

## What Is @workspace/live-stream Used For?
`@workspace/live-stream` orchestrates WebRTC live rooms and adaptive bitrate (ABR) HLS streaming:
1. **LiveKit Room Access Grants**: Mints role-based WebRTC join/publish claims (`host`, `cohost`, `viewer`) with configurable TTLs.
2. **ABR HLS Transcode Ladders**: Generates multi-resolution (`1080p`, `720p`, `480p`) FFmpeg transcode commands and `master.m3u8` playlist previews.
3. **Browser Live Playback & Publishing**: Connects `@livekit/components-react`, `hls.js`, and `dashjs` frontends to typed FastAPI control endpoints.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@livekit/components-react`, `hls.js`, `dashjs`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `livekit-api`, `aiortc`

## Python Exports (`external`)

```python
from external import (
    ABRVariant,
    HLSLadderPlan,
    HLSLadderRequest,
    LiveKitGrantClaims,
    RoomGrantRequest,
    RoomRole,
    build_abr_hls_ladder,
    mint_livekit_grant_claims,
    router,
)
```

## FastAPI Routes (`/api/live-stream`)

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/live-stream/room/grant` | Mint LiveKit WebRTC room join/publish claims for a participant (`LiveKitGrantClaims`) |
| `POST` | `/api/live-stream/hls/ladder` | Build an ABR HLS transcode ladder and `master.m3u8` preview (`HLSLadderPlan`) |

## TypeScript Exports (`@workspace/live-stream`)

```ts
import {
  getPackageMeta,
  createLiveStreamClient,
} from '@workspace/live-stream';
```

- **Functions**: `getPackageMeta()`, `createLiveStreamClient(baseUrl?)`
- **Types**: `RoomRole`, `RoomGrantRequest`, `LiveKitGrantClaims`, `ABRVariant`, `HLSLadderRequest`, `HLSLadderPlan`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_live_stream.py` |
| **Demo Run** | `python Preview/run_live_stream.py --demo` |
| **JSON Demo** | `python Preview/run_live_stream.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
