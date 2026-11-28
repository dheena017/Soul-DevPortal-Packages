# `@workspace/npc-ai` — Script Usage

React Flow dialogue trees with LLM memory in SQLite WAL.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_npc_ai.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_npc_ai.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_npc_ai.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_npc_ai.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "root": {
    "id": "act",
    "kind": "action",
    "set_key": "alert",
    "set_value": true
  },
  "blackboard": {
    "values": {
      "alert": false
    }
  }
}
```
