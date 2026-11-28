# `@workspace/whiteboard` — Script Usage

Infinite canvas whiteboarding, diagrams, and SQLite JSON graphs.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_whiteboard.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_whiteboard.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_whiteboard.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_whiteboard.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "id": "demo-001",
  "title": "Untitled Board",
  "nodes": [
    {
      "id": "demo-001",
      "label": "sample-label",
      "x": 0.0,
      "y": 0.0,
      "width": 160.0,
      "height": 64.0,
      "shape": "rectangle",
      "metadata": {
        "source": "demo"
      }
    }
  ],
  "edges": [
    {
      "id": "demo-001",
      "source": "node-1",
      "target": "node-2",
      "label": "",
      "directed": true
    }
  ]
}
```
