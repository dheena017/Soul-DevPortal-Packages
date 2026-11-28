# `@workspace/ui-prototype` — Script Usage

Motion, DnD-Kit, XState, and resizable panel prototyping.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ui_prototype.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ui_prototype.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ui_prototype.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ui_prototype.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "id": "demo-001",
  "name": "sample-name",
  "entry_screen_id": "demo-001",
  "screens": [
    {
      "id": "demo-001",
      "name": "sample-name",
      "route": "sample-route",
      "viewport_width": 1280,
      "viewport_height": 800,
      "root": {
        "id": "demo-001",
        "component_type": "sample-component_type",
        "layout": "stack",
        "props": {
          "source": "demo"
        },
        "on_click_target": "node-2",
        "children": []
      }
    }
  ],
  "transitions": [
    {
      "from_screen": "sample-from_screen",
      "to_screen": "sample-to_screen",
      "trigger_node_id": "demo-001",
      "action": "push"
    }
  ]
}
```
