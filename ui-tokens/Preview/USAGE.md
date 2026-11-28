# `@workspace/ui-tokens` — Script Usage

Tailwind 4 @theme token manager and CSS variable compiler.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ui_tokens.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ui_tokens.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ui_tokens.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ui_tokens.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "name": "app",
  "theme": "dark",
  "tokens": {
    "primary": {
      "name": "primary",
      "value": "#38bdf8",
      "token_type": "color"
    },
    "accent": {
      "name": "accent",
      "value": "{primary}",
      "token_type": "color"
    }
  }
}
```
