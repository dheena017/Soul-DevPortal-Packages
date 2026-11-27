"""FastAPI public router for @workspace/a11y-audit."""

from typing import List
from fastapi import APIRouter, HTTPException
from internal.engine import (
    audit_dom_nodes,
    audit_html,
    evaluate_contrast,
    evaluate_contrast_matrix,
    get_health,
    suggest_accessible_color,
)
from internal.models import (
    A11yAuditReport,
    A11yHealthStatus,
    ContrastMatrixRequest,
    ContrastMatrixResult,
    ContrastRequest,
    ContrastResult,
    ContrastSuggestRequest,
    ContrastSuggestResult,
    DomNodeCheck,
    HtmlAuditRequest,
)

router = APIRouter(prefix="/api/a11y-audit", tags=["a11y-audit"])


@router.get("/health", response_model=A11yHealthStatus)
async def health_check() -> A11yHealthStatus:
    """Report a11y-audit service status."""
    return get_health()


@router.post("/contrast", response_model=ContrastResult)
async def contrast_endpoint(req: ContrastRequest) -> ContrastResult:
    """Evaluate WCAG 2.1 contrast ratio between foreground and background hex colors."""
    try:
        return evaluate_contrast(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/contrast/suggest", response_model=ContrastSuggestResult)
async def contrast_suggest_endpoint(req: ContrastSuggestRequest) -> ContrastSuggestResult:
    """Suggest the closest accessible foreground hex color for a given background."""
    try:
        return suggest_accessible_color(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/contrast/matrix", response_model=ContrastMatrixResult)
async def contrast_matrix_endpoint(req: ContrastMatrixRequest) -> ContrastMatrixResult:
    """Evaluate all ordered foreground/background pairs in a named color palette."""
    try:
        return evaluate_contrast_matrix(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/audit", response_model=A11yAuditReport)
async def audit_endpoint(nodes: List[DomNodeCheck]) -> A11yAuditReport:
    """Audit DOM nodes for WCAG 2.1 accessible names, focus order, images, headings, and contrast."""
    try:
        return audit_dom_nodes(nodes)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/audit-html", response_model=A11yAuditReport)
async def audit_html_endpoint(req: HtmlAuditRequest) -> A11yAuditReport:
    """Parse raw HTML markup and run WCAG 2.1 DOM accessibility checks."""
    try:
        return audit_html(req.html)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
