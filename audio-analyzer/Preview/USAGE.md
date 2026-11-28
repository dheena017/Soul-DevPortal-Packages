# `@workspace/audio-analyzer` — Script Usage

Meyda spectral features, Librosa/Essentia/Aubio beat & pitch analysis.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_audio_analyzer.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_audio_analyzer.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_audio_analyzer.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_audio_analyzer.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "chroma_12": [
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1,
    0.1
  ]
}
```
