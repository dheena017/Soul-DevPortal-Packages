# `@workspace/auto-reframe` — Script Usage

Safe-zone overlay with YOLO/MediaPipe subject tracking (16:9 -> 9:16).

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_auto_reframe.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_auto_reframe.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_auto_reframe.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_auto_reframe.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "source_w": 10,
  "source_h": 10,
  "target_aspect": "9:16"
}
```
