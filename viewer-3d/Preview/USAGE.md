# `@workspace/viewer-3d` — Script Usage

GLTF/GLB viewer and Trimesh/Assimp/pygltflib mesh conversion.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_viewer_3d.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_viewer_3d.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_viewer_3d.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_viewer_3d.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "source_format": "glb",
  "target_format": "glb",
  "draco_compress": true,
  "embed_textures": true
}
```
