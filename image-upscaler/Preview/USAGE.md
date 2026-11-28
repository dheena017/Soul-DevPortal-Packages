# `@workspace/image-upscaler` — Script Usage

4x super-resolution, face restoration, and denoising.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_image_upscaler.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_image_upscaler.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_image_upscaler.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_image_upscaler.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "source_width": 1920,
  "source_height": 1080,
  "scale": 2,
  "model": "realesrgan-x4plus",
  "tile_size": 512,
  "tile_pad": 16,
  "face_restore": false,
  "denoise_strength": 0.25
}
```
