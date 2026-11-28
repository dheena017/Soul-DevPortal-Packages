# `@workspace/pdf-decks` — Script Usage

React-PDF, PDF.js, WeasyPrint, python-pptx, and PyMuPDF.

## Quick Commands

| Mode | Command | Description |
| :--- | :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_pdf_decks.py` | Prompts for inputs with defaults and validation |
| **Demo Run** | `python Preview/run_pdf_decks.py --demo` | Runs immediately with built-in sample input |
| **JSON Demo** | `python Preview/run_pdf_decks.py --demo --json` | Outputs machine-readable JSON |
| **Health Check** | `python Preview/run_pdf_decks.py --health` | Verifies package capabilities |
| **NPM Shortcuts** | `npm run run` / `npm run demo` | Runs via `package.json` scripts |

## Sample Input (`--input-json`)

```json
{
  "deck_title": "sample-deck_title",
  "author": "Soul-DevPortal",
  "page_size": "slide_16_9",
  "theme_accent_hex": "#6366f1",
  "slides": [
    {
      "title": "sample-title",
      "layout": "title",
      "subtitle": "sample-subtitle",
      "bullets": [
        "sample-item"
      ],
      "code": "sample-code",
      "notes": "sample-notes"
    }
  ]
}
```
