"""Core paged-HTML/CSS compiler and PDF/PPTX deck planner for pdf-decks."""

import html
from typing import Dict, Tuple

from .models import (
    DeckRenderPlan,
    DeckRequest,
    HTMLCompileResult,
    PageSize,
    SlideLayout,
)

PAGE_DIMENSIONS_MM: Dict[PageSize, Tuple[float, float]] = {
    PageSize.SLIDE_16_9: (338.67, 190.5),
    PageSize.A4_PORTRAIT: (210.0, 297.0),
    PageSize.A4_LANDSCAPE: (297.0, 210.0),
    PageSize.LETTER_PORTRAIT: (215.9, 279.4),
}


def list_page_sizes() -> Dict[str, Dict[str, float]]:
    return {k.value: {"width_mm": v[0], "height_mm": v[1]} for k, v in PAGE_DIMENSIONS_MM.items()}


def compile_deck_html(req: DeckRequest) -> HTMLCompileResult:
    """Compile a SlideSpec deck into WeasyPrint-ready paged HTML + CSS."""
    w_mm, h_mm = PAGE_DIMENSIONS_MM[req.page_size]
    accent = html.escape(req.theme_accent_hex)
    slides_html = []

    for idx, slide in enumerate(req.slides):
        title = html.escape(slide.title)
        sub = f"<p class='subtitle'>{html.escape(slide.subtitle)}</p>" if slide.subtitle else ""
        body = ""
        if slide.bullets:
            items = "".join(f"<li>{html.escape(b)}</li>" for b in slide.bullets)
            body += f"<ul>{items}</ul>"
        if slide.layout == SlideLayout.CODE_BLOCK and slide.code:
            body += f"<pre><code>{html.escape(slide.code)}</code></pre>"
        slides_html.append(
            f"<section class='slide layout-{slide.layout.value}' data-index='{idx}'>"
            f"<h1>{title}</h1>{sub}{body}</section>"
        )

    doc = (
        "<!DOCTYPE html><html><head><meta charset='utf-8'>"
        f"<title>{html.escape(req.deck_title)}</title>"
        "<style>"
        f"@page {{ size: {w_mm}mm {h_mm}mm; margin: 16mm; }}"
        f".slide {{ page-break-after: always; font-family: system-ui, sans-serif; border-top: 4px solid {accent}; padding-top: 12px; }}"
        ".slide:last-child { page-break-after: auto; }"
        "pre { background: #0f172a; color: #e2e8f0; padding: 12px; border-radius: 6px; }"
        "</style></head><body>"
        + "".join(slides_html)
        + "</body></html>"
    )
    return HTMLCompileResult(
        page_size=req.page_size,
        width_mm=w_mm,
        height_mm=h_mm,
        slide_count=len(req.slides),
        html=doc,
    )


def plan_deck_export(req: DeckRequest) -> DeckRenderPlan:
    """Estimate PDF/PPTX export footprint and WeasyPrint @page CSS rule."""
    w_mm, h_mm = PAGE_DIMENSIONS_MM[req.page_size]
    n = len(req.slides)
    return DeckRenderPlan(
        page_size=req.page_size,
        width_mm=w_mm,
        height_mm=h_mm,
        slide_count=n,
        weasyprint_css_page_rule=f"@page {{ size: {w_mm}mm {h_mm}mm; margin: 16mm; }}",
        estimated_pdf_kb=35 + n * 18,
        estimated_pptx_kb=28 + n * 14,
    )
