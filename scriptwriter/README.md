# @workspace/scriptwriter — Scriptwriting & Shot Lists

> **Domain**: 9. Studio Workflow & Delivery · **Layer**: Layer 2 · **Python**: `workspace-scriptwriter`

Fountain screenplay editor, DnD shot lists, and AI storyboards.

## What Is `@workspace/scriptwriter` Used For?

- **Fountain Screenplay Parsing**: Convert plain-text `.fountain` scripts into structured scene headings, action blocks, character cues, dialogue, parentheticals, and transitions.
- **Automated Production Shot Lists**: Extract numbered shot lists with `INT`/`EXT`, location, time of day, character rosters, and suggested framing directly from a screenplay.
- **Runtime & Pacing Estimation**: Estimate script duration in minutes and track speaking characters for pre-production scheduling and budget planning.
- **AI Storyboard & TipTap Integration**: Feed structured scene and shot metadata into `@tiptap/react` editors, `@dnd-kit/core` shot boards, or AI storyboard generators.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@tiptap/react`, `@dnd-kit/core`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiosqlite`, `pydantic-ai`, `google-genai`

## Python Exports (`external/__init__.py`)

- `ElementType`
- `ParseScriptRequest`
- `ParsedScreenplay`
- `ScriptElement`
- `ShotItem`
- `extract_shot_list`
- `parse_fountain`
- `router`

## FastAPI Routes (`/api/scriptwriter`)

| Method | Path | Response Model | Description |
| --- | --- | --- | --- |
| `POST` | `/api/scriptwriter/parse` | `ParsedScreenplay` | Parse a Fountain screenplay into structured scene, dialogue, and action elements. |
| `POST` | `/api/scriptwriter/shot-list` | `List[ShotItem]` | Parse a Fountain screenplay and extract a production shot list. |

## TypeScript Exports (`@workspace/scriptwriter`)

Re-exports all types from `external/client/types.ts` plus:

- `getPackageMeta`
- `parseScreenplay`
- `extractShotList`

## Quick Start

```ts
import { getPackageMeta, parseScreenplay, extractShotList } from '@workspace/scriptwriter';
```

```python
from scriptwriter.external import router, parse_fountain, extract_shot_list
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_scriptwriter.py` |
| **Demo Run** | `python Preview/run_scriptwriter.py --demo` |
| **JSON Demo** | `python Preview/run_scriptwriter.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
