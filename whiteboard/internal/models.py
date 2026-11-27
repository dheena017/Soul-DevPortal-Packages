"""Pydantic schemas for whiteboard."""

from typing import Any, Dict, List, Literal
from pydantic import BaseModel, Field

NodeShape = Literal["rectangle", "rounded", "diamond", "circle"]
FlowDirection = Literal["TD", "LR", "BT", "RL"]


class GraphNode(BaseModel):
    id: str = Field(..., min_length=1)
    label: str = Field(..., min_length=1)
    x: float = 0.0
    y: float = 0.0
    width: float = Field(default=160.0, gt=0.0)
    height: float = Field(default=64.0, gt=0.0)
    shape: NodeShape = "rectangle"
    metadata: Dict[str, Any] = Field(default_factory=dict)


class GraphEdge(BaseModel):
    id: str = Field(..., min_length=1)
    source: str = Field(..., min_length=1)
    target: str = Field(..., min_length=1)
    label: str = ""
    directed: bool = True


class WhiteboardGraph(BaseModel):
    id: str = Field(..., min_length=1)
    title: str = Field(default="Untitled Board", min_length=1)
    nodes: List[GraphNode] = Field(default_factory=list)
    edges: List[GraphEdge] = Field(default_factory=list)


class GraphValidationResult(BaseModel):
    valid: bool
    has_cycle: bool
    cycle_nodes: List[str] = Field(default_factory=list)
    orphan_node_ids: List[str] = Field(default_factory=list)
    dangling_edge_ids: List[str] = Field(default_factory=list)
    errors: List[str] = Field(default_factory=list)


class MermaidExportRequest(BaseModel):
    graph: WhiteboardGraph
    direction: FlowDirection = "TD"


class MermaidExportResponse(BaseModel):
    mermaid: str
    node_count: int
    edge_count: int
