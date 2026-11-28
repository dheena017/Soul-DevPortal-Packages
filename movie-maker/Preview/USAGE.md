# `@workspace/movie-maker` — Script Usage

Programmatic movie & scene composition.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_movie_maker.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_movie_maker.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_movie_maker.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_movie_maker.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "title": "sample-title",
  "fps": 30,
  "resolution": {
    "width": 1920,
    "height": 1080
  },
  "scenes": [
    {
      "id": "demo-001",
      "title": "",
      "duration_sec": 10.0,
      "layers": [
        {
          "id": "demo-001",
          "kind": "video",
          "source": "node-1",
          "start_sec": 0.0,
          "end_sec": 1.0,
          "z_index": 0,
          "opacity": 1.0
        }
      ],
      "transition_out": {
        "kind": "cut",
        "duration_sec": 0.0
      }
    }
  ]
}
```
