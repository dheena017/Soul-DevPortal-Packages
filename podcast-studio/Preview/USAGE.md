# `@workspace/podcast-studio` — Script Usage

Browser voice capture and LUFS loudness mastering.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_podcast_studio.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_podcast_studio.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_podcast_studio.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_podcast_studio.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "input_path": "sample-input_path",
  "output_path": "sample-output_path",
  "preset": "podcast_standard",
  "target_lufs": -14.0,
  "target_tp_db": -1.0,
  "target_lra": 11.0,
  "sample_rate_hz": 44100,
  "measured": {
    "input_i": 1.0,
    "input_tp": 1.0,
    "input_lra": 1.0,
    "input_thresh": 1.0,
    "target_offset": 0.0
  }
}
```
