# @workspace/a11y-audit — A11y & Contrast Auditing

> **Domain**: 10. Design Systems & UI · **Layer**: Layer 2 · **Python**: `workspace-a11y-audit`

WCAG 2.1 contrast evaluation, auto-fix color suggestions, palette contrast matrices, and DOM/HTML accessibility auditing.

## What Is @workspace/a11y-audit Used For?
- **WCAG 2.1 Contrast & Auto-Fix**: Evaluate foreground/background hex color pairs against AA/AAA thresholds (`evaluateContrast`) and compute the closest accessible color (`suggestAccessibleColor`) when a pair fails.
- **Design System Palette Matrices**: Audit every ordered pair in a brand color palette (`contrastMatrix`) to identify accessible text-on-surface combinations before shipping tokens.
- **DOM & Raw HTML Accessibility Auditing**: Inspect component trees or raw HTML markup (`audit`, `auditHtml`) for missing accessible names, image `alt` text, heading hierarchy skips, duplicate IDs, and `aria-hidden` focus traps.
- **CI/CD & Studio Accessibility Gates**: Integrate `createA11yAuditClient` in React 19 UI builders or automated checks to enforce WCAG 2.1 compliance scores.

## Stack

- **Frontend (React 19 + Vite 8 + Tailwind 4)**: TypeScript client utilities & typed API client (`@workspace/a11y-audit`)
- **Backend (FastAPI + Pydantic)**: FastAPI router & WCAG 2.1 audit engine (`fastapi`, `pydantic`, `aiosqlite`, `playwright`)

## Python Exports (`external`)

- **Router**: `router`
- **Functions**: `audit_dom_nodes`, `audit_html`, `evaluate_contrast`, `evaluate_contrast_matrix`, `suggest_accessible_color`, `get_health`, `parse_hex_rgb`, `relative_luminance`
- **Models / Enums**: `A11yAuditReport`, `A11yHealthStatus`, `A11yViolation`, `ContrastMatrixEntry`, `ContrastMatrixRequest`, `ContrastMatrixResult`, `ContrastRequest`, `ContrastResult`, `ContrastSuggestRequest`, `ContrastSuggestResult`, `DomNodeCheck`, `HtmlAuditRequest`, `ViolationSeverity`, `WcagLevel`

## FastAPI Routes

- `GET /api/a11y-audit/health` -> `A11yHealthStatus` — Report a11y-audit service status.
- `POST /api/a11y-audit/contrast` -> `ContrastResult` — Evaluate WCAG 2.1 contrast ratio between foreground and background hex colors.
- `POST /api/a11y-audit/contrast/suggest` -> `ContrastSuggestResult` — Suggest the closest accessible foreground hex color for a background.
- `POST /api/a11y-audit/contrast/matrix` -> `ContrastMatrixResult` — Evaluate all foreground/background pairs in a named color palette.
- `POST /api/a11y-audit/audit` -> `A11yAuditReport` — Audit DOM nodes for accessible names, image `alt`, heading order, duplicate IDs, `aria-hidden` focus, focus order, and contrast.
- `POST /api/a11y-audit/audit-html` -> `A11yAuditReport` — Parse raw HTML markup and run WCAG 2.1 DOM accessibility checks.

## TypeScript Exports (`@workspace/a11y-audit`)

- **Functions**: `getPackageMeta`, `parseHexColor`, `relativeLuminance`, `contrastRatio`, `meetsWcagAA`, `meetsWcagAAA`, `evaluateContrast`, `suggestAccessibleColor`, `createA11yAuditClient`
- **Types**: `A11yAuditClient`, `A11yAuditReport`, `A11yHealthStatus`, `A11yViolation`, `ContrastMatrixEntry`, `ContrastMatrixRequest`, `ContrastMatrixResult`, `ContrastRequest`, `ContrastResult`, `ContrastSuggestRequest`, `ContrastSuggestResult`, `DomNodeCheck`, `PackageMeta`, `ViolationSeverity`, `WcagLevel`

## Quick Start

```ts
import {
  evaluateContrast,
  suggestAccessibleColor,
  createA11yAuditClient,
} from '@workspace/a11y-audit';

const check = evaluateContrast({ foreground: '#999999', background: '#ffffff' });
const fix = suggestAccessibleColor({ foreground: '#999999', background: '#ffffff', target_level: 'AA' });
const client = createA11yAuditClient('http://localhost:8000');
```

```python
from external import (
    router,
    evaluate_contrast,
    suggest_accessible_color,
    evaluate_contrast_matrix,
    audit_dom_nodes,
    audit_html,
)
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_a11y_audit.py` |
| **Demo Run** | `python Preview/run_a11y_audit.py --demo` |
| **JSON Demo** | `python Preview/run_a11y_audit.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
