# `@workspace/logger` — Script Usage

5-column ANSI server logs, secret masking, browser console bridge, and Unicode startup banners

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_logger.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_logger.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_logger.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_logger.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "args": "demo-args",
  "border_color": "\u001b[96m",
  "width": null,
  "title": null,
  "kwargs": "demo-kwargs"
}
```
