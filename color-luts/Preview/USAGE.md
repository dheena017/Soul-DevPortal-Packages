# `@workspace/color-luts` — Script Usage

Three.js LUT shader passes, 3D LUTs, and tone mapping.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_color_luts.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_color_luts.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_color_luts.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_color_luts.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "exposure": 0.0,
  "contrast": 1.0,
  "saturation": 1.0,
  "gamma": 1.0,
  "lut_path": "sample-lut_path",
  "tone_map": "none"
}
```
