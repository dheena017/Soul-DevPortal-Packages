# `@workspace/ui-export` — Script Usage

Design JSON to React 19 + Tailwind 4 JSX code generator.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ui_export.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ui_export.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ui_export.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ui_export.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "component_name": "GeneratedView",
  "target": "react-tsx",
  "root": {
    "tag": "div",
    "id": "demo-001",
    "class_names": [
      "sample-item"
    ],
    "text": "A cinematic studio scene with soft volumetric lighting",
    "props": {
      "source": "demo"
    },
    "children": []
  },
  "include_styles": true
}
```
