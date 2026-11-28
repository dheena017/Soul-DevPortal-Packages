# `@workspace/telemetry` — Script Usage

Web Vitals, ErrorBoundary, psutil CPU/GPU VRAM & SSE health.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_telemetry.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_telemetry.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_telemetry.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_telemetry.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "samples": [
    {
      "name": "sample-name",
      "value": 1.0,
      "timestamp_ms": 0,
      "tags": {
        "source": "demo"
      }
    }
  ]
}
```
