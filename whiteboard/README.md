# @workspace/whiteboard — Whiteboarding & Node Graphs

> **Domain**: 2. Image & Design · **Layer**: Layer 2 · **Python**: `workspace-whiteboard`

Infinite canvas whiteboarding, diagrams, and SQLite JSON graphs.

## What Is @workspace/whiteboard Used For?

- **Node-Graph Topology Validation**: Detect cycles, orphan nodes, and dangling edges in architecture diagrams and workflow graphs.
- **Mermaid Flowchart Export**: Convert structured `WhiteboardGraph` nodes and edges into `TD`/`LR`/`BT`/`RL` Mermaid flowcharts for docs and PRs.
- **SQLite WAL Graph Persistence**: Save and reload infinite-canvas boards (`tldraw`, `Excalidraw`, `@xyflow/react`) to local SQLite storage.
- **Interactive Diagramming**: Share typed node shapes (`rectangle`, `rounded`, `diamond`, `circle`) between React Flow UIs and Python graph utilities.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `tldraw`, `@excalidraw/excalidraw`, `@xyflow/react`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiosqlite`, `mermaid-py`, `graphviz`

## Python Exports (`whiteboard.external`)

- `FlowDirection`
- `GraphEdge`
- `GraphNode`
- `GraphValidationResult`
- `MermaidExportRequest`
- `MermaidExportResponse`
- `NodeShape`
- `WhiteboardGraph`
- `export_mermaid_flowchart`
- `load_graph_sqlite`
- `router`
- `save_graph_sqlite`
- `validate_graph`

## FastAPI Routes

- `POST /api/whiteboard/validate` -> `GraphValidationResult` — Validate whiteboard nodes, edges, orphans, and cycles.
- `POST /api/whiteboard/export-mermaid` -> `MermaidExportResponse` — Export a whiteboard graph as a Mermaid flowchart.

## TypeScript Exports (`@workspace/whiteboard`)

**Functions:**
- `getPackageMeta()`
- `countOrphanNodes(graph)`
- `validateGraph(graph, baseUrl?)`
- `exportMermaid(req, baseUrl?)`

**Types:**
- `PackageMeta`
- `NodeShape`
- `FlowDirection`
- `GraphNode`
- `GraphEdge`
- `WhiteboardGraph`
- `GraphValidationResult`
- `MermaidExportRequest`
- `MermaidExportResponse`

## Quick Start

```ts
import { getPackageMeta, countOrphanNodes } from '@workspace/whiteboard';
```

```python
from whiteboard.external import router, validate_graph, export_mermaid_flowchart, save_graph_sqlite, load_graph_sqlite
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_whiteboard.py` |
| **Demo Run** | `python Preview/run_whiteboard.py --demo` |
| **JSON Demo** | `python Preview/run_whiteboard.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
