# `@workspace/live-stream` — Script Usage

LiveKit WebRTC rooms, HLS/DASH playback, and RTMP/HLS push.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_live_stream.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_live_stream.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_live_stream.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_live_stream.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "input_source": "rtmp://localhost:1935/live/stream",
  "output_dir": "./hls_out",
  "segment_duration_sec": 4,
  "include_1080p": true,
  "include_720p": true,
  "include_480p": true
}
```
