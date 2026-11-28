# `@workspace/gif-clipper` — Script Usage

Palette-optimized GIF, sticker, and short clip exporter.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_gif_clipper.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_gif_clipper.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_gif_clipper.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_gif_clipper.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "input_path": "sample-input_path",
  "output_path": "clip.gif",
  "start_sec": 0.0,
  "duration_sec": 5.0,
  "width": 480,
  "fps": 15,
  "max_colors": 128,
  "dither": "bayer",
  "bayer_scale": 3,
  "loop_count": 0
}
```
