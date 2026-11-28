# `@workspace/dam-search` — Script Usage

Virtual asset grid with sqlite-vec, OpenCLIP, and sentence-transformers.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_dam_search.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_dam_search.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_dam_search.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_dam_search.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "a": [
    0.5,
    1.0
  ],
  "b": [
    0.5,
    1.0
  ]
}
```
