# `@workspace/splats-3d` — Script Usage

Gaussian splat viewer and Nerfstudio/gsplat/PyCOLMAP reconstruction.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_splats_3d.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_splats_3d.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_splats_3d.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_splats_3d.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "splats": [
    {
      "position": {
        "x": 1.0,
        "y": 1.0,
        "z": 1.0
      },
      "scale": {
        "x": 1.0,
        "y": 1.0,
        "z": 1.0
      },
      "opacity": 1.0,
      "color_dc": {
        "x": 1.0,
        "y": 1.0,
        "z": 1.0
      }
    }
  ]
}
```
