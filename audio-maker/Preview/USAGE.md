# `@workspace/audio-maker` — Script Usage

Web Audio synthesis, neural TTS voice cloning, and AI music/SFX.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audio_maker.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_audio_maker.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_audio_maker.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_audio_maker.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "lines": [
    {
      "speaker": "sample-speaker",
      "text": "A cinematic studio scene with soft volumetric lighting",
      "voice_id": "demo-001",
      "engine": "kokoro_82m",
      "pause_after_ms": 350
    }
  ],
  "default_engine": "kokoro_82m",
  "default_voice_id": "af_heart",
  "speed": 1.0
}
```
