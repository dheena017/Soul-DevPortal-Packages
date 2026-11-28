# `@workspace/ai-avatars` — Script Usage

3D/VRM talking avatars with MuseTalk, LatentSync, SadTalker, HeyGen & Synthesia.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_avatars.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_avatars.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_avatars.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_avatars.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "script_text": "A cinematic studio scene with soft volumetric lighting",
  "model_id": "musetalk",
  "voice_wpm": 150,
  "fps": 25,
  "emotion": "neutral",
  "source_image_width": 1024,
  "source_image_height": 1024,
  "audio_duration_ms": 10
}
```
