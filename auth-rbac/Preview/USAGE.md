# `@workspace/auth-rbac` — Script Usage

Role-based access control, PBKDF2 hashing, HMAC tokens with refresh/revocation, and FastAPI guards.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_auth_rbac.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_auth_rbac.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_auth_rbac.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_auth_rbac.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "role": "admin",
  "resource": "node-1",
  "action": "sample-action"
}
```
