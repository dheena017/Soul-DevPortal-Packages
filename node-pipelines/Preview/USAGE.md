# `@workspace/node-pipelines` — Script Usage

Visual React Flow DAG editor with NetworkX topological runner.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_node_pipelines.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_node_pipelines.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_node_pipelines.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_node_pipelines.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "pipeline_id": "p1",
  "nodes": [
    {
      "node_id": "in",
      "kind": "source"
    },
    {
      "node_id": "out",
      "kind": "sink"
    }
  ],
  "edges": [
    {
      "source_node_id": "in",
      "target_node_id": "out"
    }
  ]
}
```
