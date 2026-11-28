# `@workspace/video-transcoder` — Script Usage

Hardware-accelerated NVENC/VAAPI/VideoToolbox & HLS transcoding.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_video_transcoder.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_video_transcoder.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_video_transcoder.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_video_transcoder.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "source_height": 10
}
```
