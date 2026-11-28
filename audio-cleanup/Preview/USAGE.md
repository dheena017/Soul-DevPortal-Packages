# `@workspace/audio-cleanup` — Script Usage

RNNoise WASM suppression, DeepFilterNet vocal cleanup planning, DSP PCM processing, and SQLite WAL job log.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audio_cleanup.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_audio_cleanup.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_audio_cleanup.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_audio_cleanup.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "samples": [
    0.5,
    1.0
  ],
  "sample_rate_hz": 48000
}
```
