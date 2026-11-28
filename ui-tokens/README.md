# @workspace/ui-tokens — Design Tokens & Theming

> **Domain**: 10. Design Systems & UI · **Layer**: Layer 2 · **Python**: `workspace-ui-tokens`

Tailwind 4 @theme token manager and CSS variable compiler.

## What Is @workspace/ui-tokens Used For?
- **Multi-Theme Design Systems**: Manage light and dark theme `TokenSet` definitions with semantic aliases (e.g., referencing `{color.primary}` inside surface tokens) and resolve them deterministically.
- **Tailwind 4 & CSS Custom Property Compilation**: Compile token sets into `:root` / `[data-theme="dark"]` CSS custom properties (`--color-primary`, `--spacing-md`) ready for runtime injection or build-time bundling.
- **Design-to-Code Token Syncing**: Normalize token names from Figma or design tools into valid CSS variable identifiers (`toCssVarName`) and lookup maps (`buildTokenMap`) across React 19 and FastAPI services.
- **Token Validation & Merging**: Merge base and brand-override token sets on the backend while catching circular or missing alias references before deployment.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`zustand`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `aiosqlite`)

## Python Exports (`ui_tokens.external`)
- **Router**: `router`
- **Functions / Classes**: `export_css_variables`, `get_health`, `merge_token_sets`, `resolve_token_set`, `to_css_var_name`
- **Models / Enums**: `CssExportResponse`, `DesignToken`, `ResolvedToken`, `ResolveTokensResponse`, `ThemeMode`, `TokenSet`, `TokenType`, `TokensHealthStatus`

## FastAPI Routes
- `GET /api/ui-tokens/health` -> `TokensHealthStatus` — Report ui-tokens service status.
- `POST /api/ui-tokens/resolve` -> `ResolveTokensResponse` — Resolve token alias references in a `TokenSet`.
- `POST /api/ui-tokens/export/css` -> `CssExportResponse` — Export a `TokenSet` as CSS custom properties.

## TypeScript Exports (`@workspace/ui-tokens`)
- **Functions**: `getPackageMeta`, `toCssVarName`, `buildTokenMap`, `fetchTokensHealth`, `resolveTokens`, `exportTokensCss`
- **Types**: `CssExportResponse`, `DesignToken`, `PackageMeta`, `ResolvedToken`, `ResolveTokensResponse`, `ThemeMode`, `TokenSet`, `TokenType`, `TokensHealthStatus`

## Quick Start

```ts
import { getPackageMeta, toCssVarName, buildTokenMap } from '@workspace/ui-tokens';
```

```python
from ui_tokens.external import router, resolve_token_set, export_css_variables, merge_token_sets
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_ui_tokens.py` |
| **Demo Run** | `python Preview/run_ui_tokens.py --demo` |
| **JSON Demo** | `python Preview/run_ui_tokens.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
