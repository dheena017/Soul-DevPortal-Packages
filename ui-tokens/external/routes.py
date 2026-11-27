"""FastAPI public router for @workspace/ui-tokens."""

from fastapi import APIRouter, HTTPException
from internal.engine import export_css_variables, get_health, resolve_token_set
from internal.models import (
    CssExportResponse,
    ResolveTokensResponse,
    TokenSet,
    TokensHealthStatus,
)

router = APIRouter(prefix="/api/ui-tokens", tags=["ui-tokens"])


@router.get("/health", response_model=TokensHealthStatus)
async def health_check() -> TokensHealthStatus:
    """Report ui-tokens service status."""
    return get_health()


@router.post("/resolve", response_model=ResolveTokensResponse)
async def resolve_tokens_endpoint(token_set: TokenSet) -> ResolveTokensResponse:
    """Resolve token alias references in a TokenSet."""
    try:
        return resolve_token_set(token_set)
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/export/css", response_model=CssExportResponse)
async def export_css_endpoint(token_set: TokenSet) -> CssExportResponse:
    """Export a TokenSet as CSS custom properties."""
    try:
        return export_css_variables(token_set)
    except (KeyError, ValueError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
