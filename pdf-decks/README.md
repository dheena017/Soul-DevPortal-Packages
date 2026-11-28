# `@workspace/pdf-decks` (PDF, Storyboards & Pitch Decks)

> **Domain**: 5. Publishing, Live & Management · **Layer**: Layer 2 · **Python**: `workspace-pdf-decks`

React-PDF, PDF.js, WeasyPrint, python-pptx, and PyMuPDF.

## What Is @workspace/pdf-decks Used For?
`@workspace/pdf-decks` generates print-ready PDFs, slide decks, and presentation export plans:
1. **Standard Page & Slide Dimensions**: Provides millimeter dimensions for `slide_16_9`, `a4_portrait`, `a4_landscape`, and `letter_portrait`.
2. **WeasyPrint Paged HTML Compilation**: Compiles structured slide definitions (`title`, `bullets`, `two_column`, `code_block`) with custom accent themes into paged HTML.
3. **PDF & PPTX Export Planning**: Generates WeasyPrint CSS `@page` rules and estimates output file sizes for PDF and PowerPoint exports.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `@react-pdf/renderer`, `pdfjs-dist`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `weasyprint`, `python-pptx`, `pymupdf`

## Python Exports (`external`)

```python
from external import (
    DeckRenderPlan,
    DeckRequest,
    HTMLCompileResult,
    PageSize,
    SlideLayout,
    SlideSpec,
    compile_deck_html,
    list_page_sizes,
    plan_deck_export,
    router,
)
```

## FastAPI Routes (`/api/pdf-decks`)

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/pdf-decks/page-sizes` | List supported PDF/slide page dimensions in millimeters (`Dict[str, Dict[str, float]]`) |
| `POST` | `/api/pdf-decks/deck/compile-html` | Compile a slide deck into WeasyPrint-ready paged HTML (`HTMLCompileResult`) |
| `POST` | `/api/pdf-decks/deck/plan` | Plan PDF/PPTX export dimensions and estimated output size (`DeckRenderPlan`) |

## TypeScript Exports (`@workspace/pdf-decks`)

```ts
import {
  getPackageMeta,
  createPdfDecksClient,
} from '@workspace/pdf-decks';
```

- **Functions**: `getPackageMeta()`, `createPdfDecksClient(baseUrl?)`
- **Types**: `PageSize`, `SlideLayout`, `SlideSpec`, `DeckRequest`, `HTMLCompileResult`, `DeckRenderPlan`

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_pdf_decks.py` |
| **Demo Run** | `python Preview/run_pdf_decks.py --demo` |
| **JSON Demo** | `python Preview/run_pdf_decks.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
