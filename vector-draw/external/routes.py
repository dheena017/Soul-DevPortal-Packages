"""FastAPI public router for @workspace/vector-draw."""

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from internal.engine import build_cubic_bezier_path, build_svg_document, sanitize_svg
from internal.models import (
    BezierPathRequest,
    SVGDocumentSpec,
    SanitizeSVGRequest,
    SanitizeSVGResult,
)

router = APIRouter(prefix="/api/vector-draw", tags=["vector-draw"])


@router.post("/bezier-path")
async def bezier_path_endpoint(req: BezierPathRequest) -> dict:
    """Convert control points into a smooth cubic Bezier SVG path string."""
    try:
        d = build_cubic_bezier_path(req.points, closed=req.closed)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return {"d": d}


@router.post("/build-svg")
async def build_svg_endpoint(doc: SVGDocumentSpec) -> Response:
    """Build an SVG document from vector primitives."""
    return Response(content=build_svg_document(doc), media_type="image/svg+xml")


@router.post("/sanitize-svg", response_model=SanitizeSVGResult)
async def sanitize_svg_endpoint(req: SanitizeSVGRequest) -> SanitizeSVGResult:
    """Sanitize an SVG document by removing scripts and event handlers."""
    try:
        return sanitize_svg(req.svg_content)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
