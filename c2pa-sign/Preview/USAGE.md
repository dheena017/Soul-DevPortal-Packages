# `@workspace/c2pa-sign` — Script Usage

Client & Rust-backed C2PA provenance signing and verification.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_c2pa_sign.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_c2pa_sign.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_c2pa_sign.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_c2pa_sign.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "title": "sample-title",
  "format": "video/mp4",
  "claim_generator": "Soul-DevPortal/1.0",
  "asset_sha256": "sample-asset_sha256",
  "payload_utf8": "sample-payload_utf8",
  "actions": [
    "sample-item"
  ],
  "author": "sample-author",
  "signing_secret": "local-dev-c2pa-secret"
}
```
