"""FastAPI public router for @workspace/pdf-decks."""

from typing import Dict
from fastapi import APIRouter

from internal.engine import compile_deck_html, list_page_sizes, plan_deck_export
from internal.models import DeckRenderPlan, DeckRequest, HTMLCompileResult

router = APIRouter(prefix="/api/pdf-decks", tags=["pdf-decks"])


@router.get("/page-sizes", response_model=Dict[str, Dict[str, float]])
async def get_page_sizes() -> Dict[str, Dict[str, float]]:
    """List supported PDF/slide page dimensions in millimeters."""
    return list_page_sizes()


@router.post("/deck/compile-html", response_model=HTMLCompileResult)
async def compile_html(req: DeckRequest) -> HTMLCompileResult:
    """Compile a slide deck into WeasyPrint-ready paged HTML."""
    return compile_deck_html(req)


@router.post("/deck/plan", response_model=DeckRenderPlan)
async def plan_deck(req: DeckRequest) -> DeckRenderPlan:
    """Plan PDF/PPTX export dimensions and estimated output size."""
    return plan_deck_export(req)
