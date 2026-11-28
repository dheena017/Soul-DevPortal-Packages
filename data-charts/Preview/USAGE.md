# `@workspace/data-charts` — Script Usage

D3, Recharts, Remotion frame charts, Manim, Plotly & Matplotlib.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_data_charts.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_data_charts.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_data_charts.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_data_charts.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "title": "sample-title",
  "chart_type": "bar",
  "series": [
    {
      "name": "sample-name",
      "points": [
        {
          "label": "sample-label",
          "value": 1.0,
          "x": 1.0
        }
      ]
    }
  ],
  "max_ticks": 6
}
```
