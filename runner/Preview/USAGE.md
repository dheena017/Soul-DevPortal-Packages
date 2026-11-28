# `@workspace/runner` — Script Usage

Dual-stack process supervisor, active TCP port sweep, and interactive hotkeys

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_runner.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_runner.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_runner.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_runner.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "proj_dir": "demo-proj_dir"
}
```
