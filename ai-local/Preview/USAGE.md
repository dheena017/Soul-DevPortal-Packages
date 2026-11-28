# `@workspace/ai-local` — Script Usage

Open-weight model runner for local CUDA/MPS/ONNX GPUs and browser WebGPU/WASM.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_local.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_local.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_local.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_local.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "model_id": "demo-model_id",
  "available_vram_mb": null,
  "quantization": null
}
```
