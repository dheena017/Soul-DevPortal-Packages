"""Public facade for workspace-whiteboard."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    export_mermaid_flowchart,
    load_graph_sqlite,
    save_graph_sqlite,
    validate_graph,
)
from internal.models import (  # noqa: E402
    FlowDirection,
    GraphEdge,
    GraphNode,
    GraphValidationResult,
    MermaidExportRequest,
    MermaidExportResponse,
    NodeShape,
    WhiteboardGraph,
)
from external.routes import router  # noqa: E402

__all__ = [
    "FlowDirection",
    "GraphEdge",
    "GraphNode",
    "GraphValidationResult",
    "MermaidExportRequest",
    "MermaidExportResponse",
    "NodeShape",
    "WhiteboardGraph",
    "export_mermaid_flowchart",
    "load_graph_sqlite",
    "router",
    "save_graph_sqlite",
    "validate_graph",
]
