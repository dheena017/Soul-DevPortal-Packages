"""Isolated internal unit tests for pdf-decks."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compile_deck_html, plan_deck_export
from internal.models import DeckRequest, PageSize, SlideLayout, SlideSpec


def test_compile_html_and_plan() -> None:
    req = DeckRequest(
        deck_title="Q4 Architecture",
        page_size=PageSize.SLIDE_16_9,
        slides=[
            SlideSpec(title="Intro <Script>", layout=SlideLayout.TITLE, subtitle="Overview"),
            SlideSpec(title="Code", layout=SlideLayout.CODE_BLOCK, code="print('hi')"),
        ],
    )
    compiled = compile_deck_html(req)
    assert compiled.slide_count == 2
    assert "&lt;Script&gt;" in compiled.html
    assert "338.67mm 190.5mm" in compiled.html

    plan = plan_deck_export(req)
    assert plan.estimated_pdf_kb > 35


if __name__ == "__main__":
    test_compile_html_and_plan()
    print("OK internal: pdf-decks")
