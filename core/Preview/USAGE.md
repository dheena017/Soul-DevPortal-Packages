# `@workspace/core` — Script Usage

React 19, Vite 8, Tailwind 4, TanStack Query, Zustand, FastAPI, Uvicorn & SQLite WAL foundation.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_core.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_core.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_core.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_core.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "db_path": "demo-db_path"
}
```
