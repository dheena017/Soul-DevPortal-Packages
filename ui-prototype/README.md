# @workspace/ui-prototype — Interactive Prototyping

> **Domain**: 10. Design Systems & UI · **Layer**: Layer 2 · **Python**: `workspace-ui-prototype`

Motion, DnD-Kit, XState, and resizable panel prototyping.

## What Is @workspace/ui-prototype Used For?
- **Interactive Screen Flow Validation**: Verify multi-screen `PrototypeFlow` definitions—checking that `entry_screen_id` exists, transition targets are reachable, and trigger nodes are present in the component tree.
- **Navigation Graph Generation**: Build screen-to-screen adjacency graphs (`fetchFlowGraph`) for rendering node-link flow maps and detecting dead-end screens.
- **Component Tree Inspection**: Traverse nested `ComponentNode` hierarchies in the browser (`countNodes`, `findNodeById`) to power live inspector panels and selection highlights.
- **Stateful UI Prototyping**: Combine React 19, Motion, DnD-Kit, and XState with FastAPI-backed flow validation before handing off prototypes to engineering.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`motion`, `@dnd-kit/core`, `xstate`, `react-resizable-panels`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `aiosqlite`)

## Python Exports (`ui_prototype.external`)
- **Router**: `router`
- **Functions / Classes**: `build_flow_graph`, `get_health`, `validate_prototype_flow`
- **Models / Enums**: `ComponentNode`, `FlowGraphResponse`, `IssueSeverity`, `LayoutKind`, `PrototypeFlow`, `PrototypeHealthStatus`, `PrototypeScreen`, `PrototypeValidationReport`, `ScreenTransition`, `ValidationIssue`

## FastAPI Routes
- `GET /api/ui-prototype/health` -> `PrototypeHealthStatus` — Report ui-prototype service status.
- `POST /api/ui-prototype/validate` -> `PrototypeValidationReport` — Validate a prototype flow tree and screen transitions.
- `POST /api/ui-prototype/flow-graph` -> `FlowGraphResponse` — Return screen adjacency graph for a prototype flow.

## TypeScript Exports (`@workspace/ui-prototype`)
- **Functions**: `getPackageMeta`, `countNodes`, `findNodeById`, `fetchPrototypeHealth`, `validatePrototypeFlow`, `fetchFlowGraph`
- **Types**: `ComponentNode`, `FlowGraphResponse`, `IssueSeverity`, `LayoutKind`, `PackageMeta`, `PrototypeFlow`, `PrototypeHealthStatus`, `PrototypeScreen`, `PrototypeValidationReport`, `ScreenTransition`, `ValidationIssue`

## Quick Start

```ts
import { getPackageMeta, countNodes, findNodeById } from '@workspace/ui-prototype';
```

```python
from ui_prototype.external import router, validate_prototype_flow, build_flow_graph
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ui_prototype.py` |
| **Demo Run** | `python Preview/run_ui_prototype.py --demo` |
| **JSON Demo** | `python Preview/run_ui_prototype.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
