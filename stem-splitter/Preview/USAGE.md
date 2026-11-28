# `@workspace/stem-splitter` — Script Usage

Multi-track mute/solo player and Demucs/UVR stem isolation.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_stem_splitter.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_stem_splitter.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_stem_splitter.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_stem_splitter.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "input_path": "sample-input_path",
  "duration_sec": 10.0,
  "model": "htdemucs",
  "stems": [],
  "shifts": 1,
  "overlap": 0.25,
  "output_format": "wav"
}
```
