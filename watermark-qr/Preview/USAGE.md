# `@workspace/watermark-qr` — Script Usage

QR/SVG generation, invisible watermarks, and FFmpeg overlays.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_watermark_qr.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_watermark_qr.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_watermark_qr.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_watermark_qr.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "payload_type": "url",
  "content": "https://example.com"
}
```
