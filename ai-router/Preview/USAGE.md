# `@workspace/ai-router` — Script Usage

Unified routing between Cloud APIs (LiteLLM, fal.ai, Replicate) and local GPUs with circuit breakers and fallback chains.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_router.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_router.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_router.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_router.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "modality": "llm",
  "strategy": "cost_optimized",
  "max_vram_gb": 0.0,
  "allow_cloud": true
}
```
