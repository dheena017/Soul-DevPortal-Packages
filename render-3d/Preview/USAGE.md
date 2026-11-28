# `@workspace/render-3d` — Script Usage

Post-processing, Theatre.js timelines, and headless Cycles/EEVEE.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_render_3d.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_render_3d.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_render_3d.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_render_3d.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "blend_file": "sample-blend_file",
  "output_pattern": "//renders/frame_####",
  "engine": "CYCLES",
  "width": 1920,
  "height": 1080,
  "samples": 128,
  "denoiser": "OPENIMAGEDENOISE",
  "color_transform": "AgX",
  "max_bounces": 8,
  "frame_start": 1,
  "frame_end": 1,
  "use_gpu": true
}
```
