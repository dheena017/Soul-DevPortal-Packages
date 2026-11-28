# @workspace/npc-ai — NPC Dialogue & Behavior

> **Domain**: 11. Game Dev & Physics · **Layer**: Layer 2 · **Python**: `workspace-npc-ai`

React Flow dialogue trees with LLM memory in SQLite WAL.

## What Is @workspace/npc-ai Used For?
- **Behavior Tree Execution**: Evaluate hierarchical `BTNode` trees (`sequence`, `selector`, `inverter`, `condition`, `action`) against a shared `Blackboard` (`tickBehaviorTree`) for NPC decision-making.
- **Utility AI Action Scoring**: Score candidate `UtilityAction` weights against live blackboard state (`selectUtilityAction`) to pick the highest-utility NPC behavior dynamically.
- **Visual Dialogue & Behavior Authoring**: Build `@xyflow/react` node graphs in React 19 using `createConditionNode` and `isTerminalStatus` helpers with live backend simulation.
- **Persistent NPC Memory**: Pair deterministic behavior-tree ticks with SQLite WAL-backed LLM memory and dialogue state on the FastAPI backend.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`@xyflow/react`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `aiosqlite`, `pydantic-ai`, `google-genai`)

## Python Exports (`npc_ai.external`)
- **Router**: `router`
- **Functions / Classes**: `get_health`, `select_utility_action`, `tick_behavior_tree`
- **Models / Enums**: `BTNode`, `BTNodeKind`, `BTNodeStatus`, `BTTickRequest`, `BTTickResult`, `Blackboard`, `CompareOp`, `NpcAIHealthStatus`, `UtilityAction`, `UtilitySelectRequest`, `UtilitySelectResult`

## FastAPI Routes
- `GET /api/npc-ai/health` -> `NpcAIHealthStatus` — Report npc-ai service status.
- `POST /api/npc-ai/tick` -> `BTTickResult` — Execute one tick of an NPC Behavior Tree.
- `POST /api/npc-ai/utility/select` -> `UtilitySelectResult` — Score and select the highest-utility NPC action.

## TypeScript Exports (`@workspace/npc-ai`)
- **Functions**: `getPackageMeta`, `createConditionNode`, `isTerminalStatus`, `fetchNpcAIHealth`, `tickBehaviorTree`, `selectUtilityAction`
- **Types**: `BTNode`, `BTNodeKind`, `BTNodeStatus`, `BTTickRequest`, `BTTickResult`, `Blackboard`, `BlackboardValue`, `CompareOp`, `NpcAIHealthStatus`, `PackageMeta`, `UtilityAction`, `UtilitySelectRequest`, `UtilitySelectResult`

## Quick Start

```ts
import { getPackageMeta, createConditionNode, isTerminalStatus } from '@workspace/npc-ai';
```

```python
from npc_ai.external import router, tick_behavior_tree, select_utility_action
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_npc_ai.py` |
| **Demo Run** | `python Preview/run_npc_ai.py --demo` |
| **JSON Demo** | `python Preview/run_npc_ai.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
