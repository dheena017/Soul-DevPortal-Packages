# @workspace/stock-media — Stock Media & Content Hub

> **Domain**: 7. Brand, Marketing & E-Commerce · **Layer**: Layer 2 · **Python**: `workspace-stock-media`

Infinite-scroll Pexels, Unsplash, Pixabay & Freesound proxy with SQLite cache.

## What Is @workspace/stock-media Used For?
`@workspace/stock-media` provides unified stock asset discovery and license compliance for creative timelines:
1. **Multi-Facet Stock Search**: Filters images, video, audio, and vectors by query, license type (`cc0`, `royalty_free`, `attribution_required`, `editorial`), orientation, and minimum dimensions.
2. **Asset Metadata Lookup**: Fetches normalized dimensions, duration, provider, and licensing metadata for any stock asset ID.
3. **Automated Attribution Bundles**: Generates ready-to-publish Markdown and HTML credit blocks for all assets used in a project.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@tanstack/react-query`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `httpx`, `aiosqlite`

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `build_attribution_bundle`, `get_stock_asset`, `search_stock_media`, `router`
- **Models / Types**: `AttributionBundle`, `LicenseType`, `MediaType`, `Orientation`, `StockAsset`, `StockSearchRequest`, `StockSearchResponse`

```python
from stock_media.external import router, search_stock_media, get_stock_asset, build_attribution_bundle
```

## FastAPI Routes (`/api/stock-media`)

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/stock-media/search` | Search stock media catalog with multi-facet filters. |
| `GET` | `/api/stock-media/assets/{asset_id}` | Fetch metadata for a single stock asset. |
| `POST` | `/api/stock-media/attribution` | Generate Markdown and HTML attribution credits for selected assets. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `searchStockMedia`, `getStockAsset`, `getAttributionBundle`
- **Types**: `AttributionBundle`, `LicenseType`, `MediaType`, `Orientation`, `PackageMeta`, `StockAsset`, `StockSearchRequest`, `StockSearchResponse`

```ts
import { getPackageMeta, searchStockMedia, getStockAsset, getAttributionBundle } from '@workspace/stock-media';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_stock_media.py` |
| **Demo Run** | `python Preview/run_stock_media.py --demo` |
| **JSON Demo** | `python Preview/run_stock_media.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
