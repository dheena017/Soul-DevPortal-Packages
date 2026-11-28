# `@workspace/ai-dubbing` — Script Usage

ASR + translation + voice-cloned dubbing track synchronization.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ai_dubbing.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_ai_dubbing.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_ai_dubbing.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_ai_dubbing.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "segments": [
    {
      "id": "s1",
      "start_ms": 0,
      "end_ms": 3000,
      "text": "Buenos dias"
    }
  ],
  "target_language": "es"
}
```
