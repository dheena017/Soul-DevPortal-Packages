# `@workspace/ui-studio` — Script Usage

Radix primitives, CVA, tailwind-merge, and live prop registry.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ui_studio.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ui_studio.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ui_studio.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ui_studio.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "elements": [
    {
      "id": "demo-001",
      "kind": "frame",
      "x": 1.0,
      "y": 1.0,
      "width": 1.0,
      "height": 1.0,
      "z_index": 0,
      "styles": {
        "source": "demo"
      }
    }
  ]
}
```
