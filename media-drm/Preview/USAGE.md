# `@workspace/media-drm` — Script Usage

WebCrypto + HLS AES-128 segment encryption and signed URLs.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_media_drm.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_media_drm.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_media_drm.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_media_drm.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "user_id": "u9",
  "device_id": "d1",
  "hdcp_level": 2,
  "policy": {
    "asset_id": "asset-1",
    "ttl_seconds": 120
  }
}
```
