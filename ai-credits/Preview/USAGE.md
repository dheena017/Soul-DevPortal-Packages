# `@workspace/ai-credits` — Script Usage

Token/GPU-second usage ledger, reservations, quotas, and metering dashboard in SQLite WAL.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_credits.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_credits.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_credits.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_credits.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "model_id": "demo-001",
  "input_tokens": 10,
  "output_tokens": 10
}
```
