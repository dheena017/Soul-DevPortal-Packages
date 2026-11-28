# `@workspace/media-qc` — Script Usage

SSIM, PSNR, VMAF, and LUFS automated media quality checks.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_media_qc.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_media_qc.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_media_qc.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_media_qc.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "asset_id": "demo-001",
  "media_type": "video",
  "width": 1920,
  "height": 1080,
  "fps": 30.0,
  "bitrate_kbps": 10,
  "duration_sec": 10.0,
  "peak_lufs": -14.0,
  "true_peak_db": -1.5,
  "codec": "h264"
}
```
