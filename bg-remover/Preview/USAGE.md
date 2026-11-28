# `@workspace/bg-remover` — Script Usage

WASM/local background removal and mask-based object inpainting.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_bg_remover.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_bg_remover.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_bg_remover.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_bg_remover.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "mask_rows": [
    [
      0,
      255
    ],
    [
      0,
      0
    ]
  ],
  "threshold": 128
}
```
