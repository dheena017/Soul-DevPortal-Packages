# `@workspace/ai-3d` — Script Usage

Turn text prompts and product/concept images into web-ready .glb/.usdz 3D meshes with VRAM budgeting, LOD planning, and SQLite WAL job tracking.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_3d.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_3d.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_3d.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_3d.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "vertices": 10,
  "faces": 10,
  "has_uvs": true,
  "has_normals": true,
  "texture_resolution": 1024,
  "format": "glb",
  "target_platform": "web"
}
```
