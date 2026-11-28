# `@workspace/dataset-studio` — Script Usage

Dataset curation grid with Faker/LLM generation & JSONL/Parquet export.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_dataset_studio.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_dataset_studio.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_dataset_studio.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_dataset_studio.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "records": [
    {
      "id": "demo-001",
      "text": "A cinematic studio scene with soft volumetric lighting",
      "label": "sample-label",
      "metadata": {
        "source": "demo"
      }
    }
  ]
}
```
