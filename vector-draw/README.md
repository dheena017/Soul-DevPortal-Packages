# @workspace/vector-draw — Vector Graphics & Illustration

> **Domain**: 2. Image & Design · **Layer**: Layer 2 · **Python**: `workspace-vector-draw`

Interactive vector paths, SVG generation, and raster-to-SVG tracing.

## What Is @workspace/vector-draw Used For?

- **Smooth Cubic Bezier Path Generation**: Convert freehand or anchor control points into smooth open or closed SVG `d` path strings.
- **Programmatic SVG Document Assembly**: Build clean, viewBox-scoped SVG documents from typed `rect`, `circle`, and `path` primitives.
- **XSS-Safe SVG Sanitization**: Strip `<script>` tags and inline `on*` event handlers from user-uploaded SVGs with removal counts.
- **Paper.js & Cairo/VTracer Workflows**: Connect browser vector canvases (`paper`, `fabric`, `svg.js`) to server-side SVG/PDF/PNG rendering.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: `paper`, `fabric`, `svg.js`
- **Backend (FastAPI + SQLite WAL)**: `fastapi`, `pydantic`, `pycairo`, `cairosvg`, `svgwrite`, `vtracer`

## Python Exports (`vector_draw.external`)

- `BezierPathRequest`
- `CirclePrimitive`
- `PathPrimitive`
- `RectPrimitive`
- `SVGDocumentSpec`
- `SanitizeSVGRequest`
- `SanitizeSVGResult`
- `ViewBox`
- `build_cubic_bezier_path`
- `build_svg_document`
- `router`
- `sanitize_svg`

## FastAPI Routes

- `POST /api/vector-draw/bezier-path` -> `dict` — Convert control points into a smooth cubic Bezier SVG path string.
- `POST /api/vector-draw/build-svg` -> `Response (image/svg+xml)` — Build an SVG document from vector primitives.
- `POST /api/vector-draw/sanitize-svg` -> `SanitizeSVGResult` — Sanitize an SVG document by removing scripts and event handlers.

## TypeScript Exports (`@workspace/vector-draw`)

**Functions:**
- `getPackageMeta()`
- `formatViewBox(vb)`
- `buildBezierPath(req, baseUrl?)`
- `buildSvgDocument(doc, baseUrl?)`
- `sanitizeSvg(req, baseUrl?)`

**Types:**
- `PackageMeta`
- `ViewBox`
- `RectPrimitive`
- `CirclePrimitive`
- `PathPrimitive`
- `VectorPrimitive`
- `SVGDocumentSpec`
- `BezierPathRequest`
- `BezierPathResponse`
- `SanitizeSVGRequest`
- `SanitizeSVGResult`

## Quick Start

```ts
import { getPackageMeta, formatViewBox } from '@workspace/vector-draw';
```

```python
from vector_draw.external import router, build_cubic_bezier_path, build_svg_document, sanitize_svg
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_vector_draw.py` |
| **Demo Run** | `python Preview/run_vector_draw.py --demo` |
| **JSON Demo** | `python Preview/run_vector_draw.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
