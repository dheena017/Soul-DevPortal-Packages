# `@workspace/media-proxy` — Script Usage

IndexedDB client cache, HLS.js, and ultrafast 720p/540p FFmpeg proxies.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_media_proxy.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_media_proxy.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_media_proxy.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_media_proxy.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "width": 1920,
  "height": 1080,
  "duration_sec": 10.0,
  "fps": 24.0,
  "has_audio": true
}
```
