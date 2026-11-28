# `@workspace/branch-video` — Script Usage

React Flow branch builder, HTML5 video overlay, and SQLite analytics.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_branch_video.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_branch_video.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_branch_video.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_branch_video.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "graph_id": "demo-001",
  "start_node_id": "demo-001",
  "nodes": [
    {
      "node_id": "demo-001",
      "title": "sample-title",
      "video_uri": "https://example.com/asset.mp4",
      "duration_sec": 10.0,
      "is_terminal": false,
      "choices": [
        {
          "choice_id": "demo-001",
          "label": "sample-label",
          "target_node_id": "node-2",
          "required_flag": "sample-required_flag",
          "set_flag": "sample-set_flag"
        }
      ]
    }
  ]
}
```
