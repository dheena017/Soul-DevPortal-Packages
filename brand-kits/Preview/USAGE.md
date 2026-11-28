# `@workspace/brand-kits` — Script Usage

Tailwind 4 @theme variables, Zustand store, fonttools & SQLite brand_kits.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_brand_kits.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_brand_kits.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_brand_kits.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_brand_kits.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "id": "demo-001",
  "name": "sample-name",
  "slug": "sample-slug",
  "colors": [
    {
      "name": "sample-name",
      "hex": "#38bdf8"
    }
  ],
  "fonts": {
    "heading": "Inter, sans-serif",
    "body": "Inter, sans-serif",
    "mono": "JetBrains Mono, monospace"
  },
  "border_radius_px": 10,
  "logo_url": "https://example.com/asset.mp4",
  "created_at": "sample-created_at",
  "updated_at": "sample-updated_at"
}
```
