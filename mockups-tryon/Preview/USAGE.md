# `@workspace/mockups-tryon` — Script Usage

R3F Decal mockups, OpenCV homography warp, and IDM-VTON.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_mockups_tryon.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_mockups_tryon.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_mockups_tryon.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_mockups_tryon.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "model_image_w": 10,
  "model_image_h": 10,
  "garment_image_w": 10,
  "garment_image_h": 10,
  "category": "upper_body",
  "guidance_scale": 2.0,
  "num_inference_steps": 30,
  "seed": 10
}
```
