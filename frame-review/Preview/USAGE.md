# `@workspace/frame-review` — Script Usage

On-frame Konva annotations synced via FastAPI WebSockets & SQLite WAL.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_frame_review.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_frame_review.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_frame_review.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_frame_review.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "frame_index": 10,
  "fps": 24.0,
  "drop_frame": false
}
```
