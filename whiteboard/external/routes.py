"""FastAPI public router for @workspace/whiteboard."""

from fastapi import APIRouter
from internal.engine import export_mermaid_flowchart, validate_graph
from internal.models import (
    GraphValidationResult,
    MermaidExportRequest,
    MermaidExportResponse,
    WhiteboardGraph,
)

router = APIRouter(prefix="/api/whiteboard", tags=["whiteboard"])


@router.post("/validate", response_model=GraphValidationResult)
async def validate_graph_endpoint(graph: WhiteboardGraph) -> GraphValidationResult:
    """Validate whiteboard nodes, edges, orphans, and cycles."""
    return validate_graph(graph)


@router.post("/export-mermaid", response_model=MermaidExportResponse)
async def export_mermaid_endpoint(req: MermaidExportRequest) -> MermaidExportResponse:
    """Export a whiteboard graph as a Mermaid flowchart."""
    mermaid = export_mermaid_flowchart(req.graph, direction=req.direction)
    return MermaidExportResponse(
        mermaid=mermaid,
        node_count=len(req.graph.nodes),
        edge_count=len(req.graph.edges),
    )
