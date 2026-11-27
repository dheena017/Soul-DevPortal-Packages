"""Pydantic schemas for node-pipelines (visual DAG topological sort & execution plan)."""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class PipelineNode(BaseModel):
    node_id: str = Field(..., min_length=1)
    kind: str = Field(..., min_length=1)
    params: Dict[str, Any] = Field(default_factory=dict)


class PipelineEdge(BaseModel):
    source_node_id: str
    target_node_id: str
    source_port: str = "out"
    target_port: str = "in"


class PipelineGraph(BaseModel):
    pipeline_id: str
    nodes: List[PipelineNode] = Field(..., min_length=1)
    edges: List[PipelineEdge] = Field(default_factory=list)


class ValidationResult(BaseModel):
    valid: bool
    has_cycle: bool
    topological_order: List[str] = Field(default_factory=list)
    cycle_nodes: List[str] = Field(default_factory=list)
    missing_node_refs: List[str] = Field(default_factory=list)


class ExecutionStage(BaseModel):
    stage_index: int
    node_ids: List[str]


class ExecutionPlan(BaseModel):
    pipeline_id: str
    total_nodes: int
    total_stages: int
    topological_order: List[str]
    stages: List[ExecutionStage]
