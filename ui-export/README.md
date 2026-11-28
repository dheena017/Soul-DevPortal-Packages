# @workspace/ui-export — Design-to-Code Export

> **Domain**: 10. Design Systems & UI · **Layer**: Layer 2 · **Python**: `workspace-ui-export`

Design JSON to React 19 + Tailwind 4 JSX code generator.

## What Is @workspace/ui-export Used For?
- **Design-to-React TSX Generation**: Convert hierarchical `UINode` JSON trees into clean, formatted React 19 + Tailwind 4 `.tsx` components (`generateUiCode`).
- **Multi-Framework Code Export**: Emit `react-tsx`, `vue-sfc`, or `html-css` artifacts from a single intermediate representation with matching file extensions (`getExtensionForTarget`).
- **Safe Component Naming**: Normalize arbitrary design layer names into valid PascalCase component identifiers (`sanitizeComponentName`).
- **Live Code Preview Pipelines**: Stream generated code and line counts from the FastAPI `/api/ui-export/generate` endpoint into IDE or studio preview panes.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `pydantic-ai`, `google-genai`)

## Python Exports (`ui_export.external`)
- **Router**: `router`
- **Functions / Classes**: `generate_ui_code`, `get_health`, `sanitize_component_name`
- **Models / Enums**: `ExportHealthStatus`, `ExportRequest`, `ExportTarget`, `ExportedArtifact`, `UINode`

## FastAPI Routes
- `GET /api/ui-export/health` -> `ExportHealthStatus` — Report ui-export service status.
- `POST /api/ui-export/generate` -> `ExportedArtifact` — Generate React TSX, HTML/CSS, or Vue SFC code from a `UINode` tree.

## TypeScript Exports (`@workspace/ui-export`)
- **Functions**: `getPackageMeta`, `sanitizeComponentName`, `getExtensionForTarget`, `fetchExportHealth`, `generateUiCode`
- **Types**: `ExportedArtifact`, `ExportHealthStatus`, `ExportRequest`, `ExportTarget`, `PackageMeta`, `UINode`

## Quick Start

```ts
import { getPackageMeta, sanitizeComponentName, getExtensionForTarget } from '@workspace/ui-export';
```

```python
from ui_export.external import router, generate_ui_code, sanitize_component_name
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ui_export.py` |
| **Demo Run** | `python Preview/run_ui_export.py --demo` |
| **JSON Demo** | `python Preview/run_ui_export.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
