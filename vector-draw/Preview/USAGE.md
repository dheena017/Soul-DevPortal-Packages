# `@workspace/vector-draw` — Script Usage

Interactive vector paths, SVG generation, and raster-to-SVG tracing.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_vector_draw.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_vector_draw.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_vector_draw.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_vector_draw.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "primitives": [
    {
      "kind": "rect",
      "width": 100,
      "height": 50
    }
  ]
}
```
