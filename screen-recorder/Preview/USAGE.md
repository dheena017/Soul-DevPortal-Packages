# `@workspace/screen-recorder` — Script Usage

Browser MediaRecorder capture and WebM-to-MP4 remuxing.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_screen_recorder.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_screen_recorder.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_screen_recorder.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_screen_recorder.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "input_webm": "sample-input_webm",
  "output_mp4": "recording.mp4",
  "video_codec": "libx264",
  "audio_codec": "aac",
  "faststart": true,
  "target_fps": 30
}
```
