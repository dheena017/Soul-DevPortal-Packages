# `@workspace/ai-inpaint` — Script Usage

Konva mask/motion brush with SAM2, ProPainter, Kling 4.0 & MiniMax H3.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_inpaint.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_inpaint.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_inpaint.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_inpaint.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "model_id": "propainter",
  "frame_width": 1920,
  "frame_height": 1080,
  "total_frames": 10,
  "fps": 24,
  "regions": [
    {
      "id": "demo-001",
      "shape": "bbox",
      "bbox": {
        "x": 10,
        "y": 10,
        "width": 1920,
        "height": 1080
      },
      "points": [
        {
          "x": 10,
          "y": 10
        }
      ],
      "feather_px": 4,
      "start_frame": 0,
      "end_frame": 10
    }
  ],
  "temporal_window": 10,
  "temporal_overlap": 8
}
```
