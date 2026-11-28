# `@workspace/ai-video` — Script Usage

Local (LTX-2.5, Wan 2.2, HunyuanVideo, CogVideoX) & Cloud (Veo 3.1, Seedance, Kling, Runway).

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_video.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_video.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_video.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_video.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "model_id": "ltx-2.5",
  "prompt": "A neon cyberpunk street",
  "width": 1280,
  "height": 720,
  "duration_sec": 5.0,
  "fps": 24
}
```
