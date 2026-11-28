# `@workspace/image-editor` — Script Usage

Crop, filters, and high-speed pyvips/OpenCV image transforms.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_image_editor.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_image_editor.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_image_editor.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_image_editor.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "source_width": 1920,
  "source_height": 1080,
  "crop": {
    "x": 10,
    "y": 10,
    "width": 1920,
    "height": 1080
  },
  "resize": {
    "width": 1920,
    "height": 1080,
    "mode": "fit"
  },
  "rotate_flip": {
    "angle_deg": 0,
    "flip_h": false,
    "flip_v": false
  },
  "filters": {
    "brightness": 1.0,
    "contrast": 1.0,
    "saturation": 1.0,
    "blur_sigma": 0.0
  }
}
```
