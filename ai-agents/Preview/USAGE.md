# `@workspace/ai-agents` — Script Usage

Structured LLM agents, shot-list planning, prompt enhancement, SSE streaming, and SQLite WAL run tracking across Gemini, OpenAI, and Anthropic.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_agents.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_agents.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_agents.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_agents.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "concept": "demo-concept",
  "num_shots": 3,
  "total_duration_sec": 15.0
}
```
