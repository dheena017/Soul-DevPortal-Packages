# @workspace/core — Shared Core Foundation

> **Domain**: 0. Core Foundation · **Layer**: Layer 0 · **Python**: `workspace-core`

React 19, Vite 8, Tailwind 4, TanStack Query, Zustand, FastAPI, Uvicorn & SQLite WAL foundation.

## What Is @workspace/core Used For?

- **Unified App Foundation**: Provides the shared React 19, Vite 8, Tailwind 4, TanStack Query, and Zustand baseline across all Soul-DevPortal studio apps.
- **SQLite WAL Persistence**: Configures SQLite Write-Ahead Logging (`configure_sqlite_wal`) for concurrent async FastAPI reads/writes without database lock contention.
- **Browser FFmpeg.wasm Vite Setup**: Supplies `ffmpegWasmViteConfig()` with the required COOP/COEP headers (`Cross-Origin-Opener-Policy`, `Cross-Origin-Embedder-Policy`) for SharedArrayBuffer video processing.
- **Environment & Capability Healthchecks**: Probes installed engines (`has_ffmpeg`, `/api/core/health`) so studio UIs can adapt to available local tools.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `react`, `vite`, `tailwindcss`, `@tailwindcss/vite`, `@tanstack/react-query`, `zustand`, `react-router`, `lucide-react`, `openapi-fetch`
- **Backend (FastAPI + SQLite WAL)**: `fastapi[standard]`, `uvicorn[standard]`, `sqlalchemy[asyncio]`, `aiosqlite`, `alembic`, `pydantic-settings`, `httpx`, `huey`

## Python Exports (`core.external`)

- `CapabilityReport`
- `configure_sqlite_wal`
- `get_capabilities`
- `has_ffmpeg`
- `router`

## FastAPI Routes

- `GET /api/core/health` -> `CapabilityReport` — Report package readiness and installed optional engines.

## TypeScript Exports (`@workspace/core`)

**Functions:**
- `getPackageMeta()`
- `ffmpegWasmViteConfig(options?)`
- `fetchHealth(baseUrl?)`

**Types:**
- `CapabilityResponse`
- `PackageMeta`
- `FfmpegWasmViteOptions`

## Quick Start

```ts
import { getPackageMeta, ffmpegWasmViteConfig } from '@workspace/core';
```

```python
from core.external import router, get_capabilities, configure_sqlite_wal, has_ffmpeg
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_core.py` |
| **Demo Run** | `python Preview/run_core.py --demo` |
| **JSON Demo** | `python Preview/run_core.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
