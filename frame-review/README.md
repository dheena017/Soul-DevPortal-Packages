# @workspace/frame-review — Frame-Accurate Review

> **Domain**: 9. Studio Workflow & Delivery · **Layer**: Layer 2 · **Python**: `workspace-frame-review`

On-frame Konva annotations synced via FastAPI WebSockets & SQLite WAL.

## What Is `@workspace/frame-review` Used For?

- **Frame-Accurate Video Dailies & QA**: Pin review comments to exact 0-based frame indices and SMPTE timecodes (`HH:MM:SS:FF` or drop-frame) for VFX, color, and edit reviews.
- **Timecode Conversion Utilities**: Convert bidirectionally between SMPTE timecodes and frame numbers across 24, 29.97, 30, and 60 fps timelines.
- **Editorial Note Resolution Workflow**: Track `open` and `resolved` review notes per media asset, update feedback in place, and filter unresolved items for editors.
- **Canvas Annotation Sync**: Pair persisted frame-comment records in SQLite WAL with `react-konva` spatial drawings on top of video frames.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `react-konva`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiosqlite`

## Python Exports (`external/__init__.py`)

- `CommentStatus`
- `FrameComment`
- `FrameCommentCreate`
- `FrameCommentStore`
- `FrameCommentUpdate`
- `FrameToTimecodeRequest`
- `TimecodeResult`
- `TimecodeToFrameRequest`
- `frame_to_timecode`
- `router`
- `timecode_to_frame`

## FastAPI Routes (`/api/frame-review`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/frame-review/timecode/to-frame` | `TimecodeResult` | Convert SMPTE timecode to a 0-based frame index. |
| `POST` | `/api/frame-review/timecode/from-frame` | `TimecodeResult` | Convert a 0-based frame index to SMPTE timecode. |
| `POST` | `/api/frame-review/comments` | `FrameComment (201)` | Create a frame-accurate review comment. |
| `GET` | `/api/frame-review/comments/{asset_id}` | `List[FrameComment]` | List review comments for an asset (optional status filter). |
| `PATCH` | `/api/frame-review/comments/{comment_id}` | `FrameComment` | Update or resolve a review comment. |
| `DELETE` | `/api/frame-review/comments/{comment_id}` | `dict` | Delete a review comment by ID. |

## TypeScript Exports (`@workspace/frame-review`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `timecodeToFrame`
- `frameToTimecode`
- `createFrameComment`
- `listFrameComments`
- `updateFrameComment`
- `deleteFrameComment`

## Quick Start

```ts
import {
  getPackageMeta,
  timecodeToFrame,
  frameToTimecode,
  createFrameComment,
  listFrameComments,
  updateFrameComment,
  deleteFrameComment,
} from '@workspace/frame-review';
```

```python
from frame_review.external import router, FrameCommentStore, frame_to_timecode, timecode_to_frame
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_frame_review.py` |
| **Demo Run** | `python Preview/run_frame_review.py --demo` |
| **JSON Demo** | `python Preview/run_frame_review.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
