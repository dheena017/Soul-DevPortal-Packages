# `@workspace/vfx-engine` — Script Usage

WebGL compositing, chromakey, and MediaPipe tracking.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_vfx_engine.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_vfx_engine.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_vfx_engine.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_vfx_engine.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "key_color": {
    "r": 0,
    "g": 255,
    "b": 0
  },
  "similarity": 0.15,
  "smoothness": 0.08,
  "spill_reduction": 0.35
}
```
