# `@workspace/version-history` — Script Usage

Zundo/Immer undo-redo and JSON-Patch timeline revisions in SQLite WAL.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_version_history.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_version_history.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_version_history.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_version_history.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "version": "1.2.0",
  "part": "patch"
}
```
