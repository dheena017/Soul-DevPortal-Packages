# `@workspace/dam-search` (DAM & AI Search (RAG))

> **Domain**: 5. Publishing, Live & Management · **Layer**: Layer 2 · **Python**: `workspace-dam-search`

Virtual asset grid with sqlite-vec, OpenCLIP, and sentence-transformers.

## What Is @workspace/dam-search Used For?
`@workspace/dam-search` powers local-first digital asset management (DAM) and hybrid semantic search:
1. **Multi-Modal Asset Indexing**: Upserts image, video, audio, 3D model, and document metadata alongside vector embeddings into a SQLite WAL index.
2. **Hybrid Tag + Vector Search**: Combines required tag filtering, media-type filtering, cosine similarity, and tag-overlap boosting to rank matching assets.
3. **Index Telemetry**: Reports live asset counts and SQLite WAL journal status for virtualized `@tanstack/react-table` / `@tanstack/react-virtual` asset grids.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@tanstack/react-table`, `@tanstack/react-virtual`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiosqlite`, `sqlite-vec`, `open-clip-torch`, `sentence-transformers`
- **Local / Open-Weight Models**: OpenCLIP, SentenceTransformers

## Python Exports (`external`)

```python
from external import (
    DEFAULT_INDEX,
    DamSQLiteIndex,
    HybridSearchRequest,
    MediaAssetRecord,
    MediaType,
    SQLiteIndexStats,
    ScoredAssetResult,
    cosine_similarity,
    router,
)
```

## FastAPI Routes (`/api/dam-search`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/dam-search/stats` | Return SQLite WAL index statistics (`SQLiteIndexStats`) |
| `POST` | `/api/dam-search/assets` | Upsert a media asset and its embedding into the SQLite index (`SQLiteIndexStats`) |
| `POST` | `/api/dam-search/search` | Run hybrid tag-filtered + cosine-similarity search (`List[ScoredAssetResult]`) |

## TypeScript Exports (`@workspace/dam-search`)

```ts
import {
  getPackageMeta,
  createDamSearchClient,
} from '@workspace/dam-search';
```

- **Functions**: `getPackageMeta()`, `createDamSearchClient(baseUrl?)`
- **Types**: `MediaType`, `MediaAssetRecord`, `HybridSearchRequest`, `ScoredAssetResult`, `SQLiteIndexStats`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_dam_search.py` |
| **Demo Run** | `python Preview/run_dam_search.py --demo` |
| **JSON Demo** | `python Preview/run_dam_search.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
