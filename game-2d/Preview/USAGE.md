# `@workspace/game-2d` — Script Usage

PixiJS/Phaser 2D canvas, tilemaps, and sprite-atlas packer.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_game_2d.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_game_2d.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_game_2d.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_game_2d.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "bodies": [
    {
      "id": "demo-001",
      "x": 1.0,
      "y": 1.0,
      "width": 1.0,
      "height": 1.0,
      "vx": 0.0,
      "vy": 0.0,
      "restitution": 0.5,
      "is_static": false
    }
  ]
}
```
