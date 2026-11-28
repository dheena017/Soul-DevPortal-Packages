# @workspace/version-history — Project Version Control

> **Domain**: 9. Studio Workflow & Delivery · **Layer**: Layer 2 · **Python**: `workspace-version-history`

Zundo/Immer undo-redo and JSON-Patch timeline revisions in SQLite WAL.

## What Is `@workspace/version-history` Used For?

- **Content-Addressed Project Snapshots**: Persist immutable, SHA-256-hashed project states with parent lineage, author metadata, and commit messages in SQLite WAL.
- **Structural Timeline Diffing**: Recursively compare two JSON project payloads to surface exact `added`, `removed`, and `changed` paths between revisions.
- **Semantic Release Versioning**: Bump `major`, `minor`, or `patch` SemVer tags consistently when publishing project milestones or template releases.
- **Non-Destructive Editorial Rollback**: Power studio revision browsers and undo/redo audit trails alongside `zundo` and `immer`.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `zundo`, `immer`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiosqlite`, `jsonpatch`

## Python Exports (`external/__init__.py`)

- `CreateSnapshotRequest`
- `DiffKind`
- `ProjectSnapshot`
- `SemVerBumpRequest`
- `SemVerPart`
- `SemVerResult`
- `SnapshotDiffItem`
- `SnapshotDiffReport`
- `SnapshotDiffRequest`
- `VersionHistoryStore`
- `bump_semver`
- `diff_snapshots`
- `router`

## FastAPI Routes (`/api/version-history`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/version-history/snapshots` | `ProjectSnapshot (201)` | Create a content-addressed project snapshot. |
| `GET` | `/api/version-history/snapshots/{project_id}` | `List[ProjectSnapshot]` | List snapshots for a project in chronological order. |
| `POST` | `/api/version-history/diff` | `SnapshotDiffReport` | Compute a recursive structural diff between two snapshot payloads. |
| `POST` | `/api/version-history/semver/bump` | `SemVerResult` | Bump a semantic version string. |

## TypeScript Exports (`@workspace/version-history`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `createSnapshot`
- `listSnapshots`
- `diffSnapshots`
- `bumpSemVer`

## Quick Start

```ts
import {
  getPackageMeta,
  createSnapshot,
  listSnapshots,
  diffSnapshots,
  bumpSemVer,
} from '@workspace/version-history';
```

```python
from version_history.external import router, VersionHistoryStore, diff_snapshots, bump_semver
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_version_history.py` |
| **Demo Run** | `python Preview/run_version_history.py --demo` |
| **JSON Demo** | `python Preview/run_version_history.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
