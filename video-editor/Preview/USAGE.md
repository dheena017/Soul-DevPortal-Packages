# `@workspace/video-editor` — Script Usage

Timeline video editing with FFmpeg WASM & PyAV.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_video_editor.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_video_editor.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_video_editor.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_video_editor.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "tracks": [
    {
      "id": "v1",
      "kind": "video"
    }
  ],
  "clips": [
    {
      "id": "c1",
      "source": "in.mp4",
      "track_id": "v1",
      "in_sec": 0.0,
      "out_sec": 5.0,
      "timeline_start_sec": 0.0
    }
  ]
}
```
