# `@workspace/ai-evals` — Script Usage

Model latency/cost benchmarking, deterministic JSON/regex evaluators, CI regression gates, and SQLite WAL benchmark history.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_evals.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_evals.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_evals.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_evals.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "output_text": "{\"ok\": true}",
  "require_valid_json": true,
  "required_json_keys": [
    "ok"
  ]
}
```
