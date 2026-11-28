# `@workspace/ai-rigging` — Script Usage

VRM/Rive character rigging with UniRig, MediaPipe & Blender Python.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_rigging.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_rigging.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_rigging.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_rigging.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "joints": [
    {
      "name": "sample-name",
      "x": 1.0,
      "y": 1.0,
      "z": 0.0,
      "parent": "sample-parent",
      "confidence": 1.0
    }
  ],
  "armature_name": "SoulCharacterRig",
  "mesh_name": "sample-mesh_name",
  "auto_weight_paint": true,
  "coordinate_scale": 1.0
}
```
