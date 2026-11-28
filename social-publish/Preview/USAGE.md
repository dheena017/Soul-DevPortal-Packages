# `@workspace/social-publish` — Script Usage

Calendar scheduler backed by APScheduler SQLite job store.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_social_publish.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_social_publish.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_social_publish.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_social_publish.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "caption": "Studio demo clip",
  "asset": {
    "width": 1080,
    "height": 1920,
    "duration_sec": 30.0
  },
  "platforms": [
    "youtube_shorts"
  ]
}
```
