# `@workspace/image-maker` — Script Usage

Canvas/SVG composition and local FLUX.1/SDXL/ComfyUI generation.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_image_maker.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_image_maker.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_image_maker.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_image_maker.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "positive": "sample-positive",
  "negative": "",
  "width": 1024,
  "height": 1024,
  "steps": 20,
  "cfg_scale": 3.5,
  "seed": 42,
  "sampler": "euler",
  "scheduler": "normal",
  "model_preset": "flux1-dev"
}
```
