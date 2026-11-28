# `@workspace/batch-render` — Script Usage

CSV-driven Remotion & FFmpeg batch rendering with deduplication and SQLite WAL job queue.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_batch_render.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_batch_render.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_batch_render.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_batch_render.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "job_name": "demo-batch",
  "project_id": "demo-001",
  "items": [
    {
      "id": "item-1",
      "source_path": "in.mp4",
      "duration_sec": 10.0,
      "presets": [
        "1080p-landscape"
      ]
    }
  ]
}
```
