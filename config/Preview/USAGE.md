# `@workspace/config` — Script Usage

Authoritative monorepo port matrix, Tailwind v4 tokens, TSConfig & Prettier presets

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_config.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_config.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_config.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_config.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "project_id": "demo-project_id"
}
```
