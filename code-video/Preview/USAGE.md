# `@workspace/code-video` — Script Usage

Shiki Magic Move, Remotion, Manim, Pygments & Playwright capture.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_code_video.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_code_video.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_code_video.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_code_video.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "slides": [
    {
      "title": "sample-title",
      "code": "sample-code",
      "language": "python",
      "hold_sec": 1.5
    }
  ],
  "chars_per_sec": 35.0
}
```
