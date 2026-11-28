# `@workspace/scriptwriter` — Script Usage

Fountain screenplay editor, DnD shot lists, and AI storyboards.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_scriptwriter.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_scriptwriter.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_scriptwriter.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_scriptwriter.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "fountain_text": "demo-fountain_text",
  "title": null
}
```
