# `@workspace/physics-3d` — Script Usage

Rapier/Cannon-es browser physics and PyBullet/Trimesh collision baking.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_physics_3d.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_physics_3d.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_physics_3d.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_physics_3d.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "bodies": [
    {
      "id": "ball",
      "position": {
        "x": 0.0,
        "y": 5.0,
        "z": 0.0
      }
    }
  ],
  "dt": 0.1
}
```
