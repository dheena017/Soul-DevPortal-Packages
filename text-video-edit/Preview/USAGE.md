# `@workspace/text-video-edit` — Script Usage

Word-linked Tiptap transcript editor driving FFmpeg EDL cuts.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_text_video_edit.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_text_video_edit.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_text_video_edit.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_text_video_edit.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "kept_ranges": [
    {
      "start_sec": 1.0,
      "end_sec": 1.0,
      "duration_sec": 10.0
    }
  ]
}
```
