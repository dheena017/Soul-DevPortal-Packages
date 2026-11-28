# `@workspace/motion-2d` — Script Usage

2D motion graphics, Lottie, Rive, and UI animation.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_motion_2d.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_motion_2d.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_motion_2d.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_motion_2d.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "t": 1.0,
  "p1x": 1.0,
  "p1y": 1.0,
  "p2x": 1.0,
  "p2y": 1.0
}
```
