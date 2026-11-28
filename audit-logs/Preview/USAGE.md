# `@workspace/audit-logs` — Script Usage

Immutable SQLite WAL audit log viewer with PII masking.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audit_logs.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_audit_logs.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_audit_logs.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_audit_logs.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{}
```
