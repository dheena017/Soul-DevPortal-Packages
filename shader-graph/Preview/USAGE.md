# `@workspace/shader-graph` — Script Usage

GLSL/WGSL node shader graph and PBR texture map generator.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_shader_graph.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_shader_graph.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_shader_graph.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_shader_graph.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "name": "CustomShader",
  "nodes": [
    {
      "id": "demo-001",
      "op": "input",
      "output_type": "float",
      "params": {
        "source": "demo"
      }
    }
  ],
  "edges": [
    {
      "from_node": "sample-from_node",
      "from_port": "out",
      "to_node": "sample-to_node",
      "to_port": "a"
    }
  ]
}
```
