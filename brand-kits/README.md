# @workspace/brand-kits — Brand Kits & Governance

> **Domain**: 7. Brand, Marketing & E-Commerce · **Layer**: Layer 2 · **Python**: `workspace-brand-kits`

Tailwind 4 @theme variables, Zustand store, fonttools & SQLite brand_kits.

## What Is @workspace/brand-kits Used For?
`@workspace/brand-kits` centralizes brand identity tokens and theme generation for multi-brand studios:
1. **Multi-Brand Token Persistence**: Stores brand palettes, heading/body/mono font stacks, border radii, and logo URLs in SQLite WAL with full CRUD APIs.
2. **Tailwind v4 `@theme` Generation**: Compiles any stored brand kit into a ready-to-inject Tailwind CSS v4 `@theme` block with accurate token counts.
3. **White-Label & Campaign Switching**: Lets marketing, video, and mockup tools dynamically swap brand themes at runtime via Zustand and typed REST clients.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `zustand`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `aiosqlite`, `fonttools`

## Python Exports (`external/__init__.py`)

- **Functions / Router**: `generate_tailwind_theme`, `get_default_store`, `router`
- **Models / Types**: `BrandColor`, `BrandFonts`, `BrandKit`, `BrandKitCreate`, `BrandKitStore`, `BrandKitUpdate`, `TailwindThemeResponse`

```python
from brand_kits.external import router, BrandKitStore, get_default_store, generate_tailwind_theme
```

## FastAPI Routes (`/api/brand-kits`)

| Method | Path | Description |
| --- | --- | --- |
| `POST` | `/api/brand-kits` | Create a new brand kit (201). |
| `GET` | `/api/brand-kits` | List all brand kits. |
| `GET` | `/api/brand-kits/{kit_id}` | Fetch a brand kit by ID or slug. |
| `PATCH` | `/api/brand-kits/{kit_id}` | Update an existing brand kit. |
| `DELETE` | `/api/brand-kits/{kit_id}` | Delete a brand kit. |
| `GET` | `/api/brand-kits/{kit_id}/tailwind-theme` | Generate a Tailwind v4 `@theme` CSS block for a brand kit. |

## TypeScript Exports (`external/client/index.ts`)

- **Functions**: `getPackageMeta`, `createBrandKit`, `listBrandKits`, `getBrandKit`, `updateBrandKit`, `deleteBrandKit`, `getTailwindTheme`
- **Types**: `BrandColor`, `BrandFonts`, `BrandKit`, `BrandKitCreate`, `BrandKitUpdate`, `DeleteBrandKitResponse`, `PackageMeta`, `TailwindThemeResponse`

```ts
import { getPackageMeta, createBrandKit, listBrandKits, getBrandKit, updateBrandKit, deleteBrandKit, getTailwindTheme } from '@workspace/brand-kits';
```

## Testing

```bash
python tests/test_internal.py
python tests/test_external.py
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_brand_kits.py` |
| **Demo Run** | `python Preview/run_brand_kits.py --demo` |
| **JSON Demo** | `python Preview/run_brand_kits.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
