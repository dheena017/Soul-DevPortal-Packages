# `@workspace/stock-media` — Script Usage

Infinite-scroll Pexels, Unsplash, Pixabay & Freesound proxy with SQLite cache.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_stock_media.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_stock_media.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_stock_media.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_stock_media.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "query": "workspace"
}
```
