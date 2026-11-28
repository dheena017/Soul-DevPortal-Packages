# `@workspace/a11y-audit` — Script Usage

WCAG 2.1 contrast, color auto-fix, palette matrix, and DOM/HTML accessibility auditing.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_a11y_audit.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_a11y_audit.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_a11y_audit.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_a11y_audit.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "foreground": "#111827",
  "background": "#f8fafc"
}
```
