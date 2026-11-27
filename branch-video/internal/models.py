"""Pydantic schemas for branch-video (interactive branching video narrative graph)."""

from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class ChoiceOption(BaseModel):
    choice_id: str
    label: str
    target_node_id: str
    required_flag: Optional[str] = None
    set_flag: Optional[str] = None


class VideoNode(BaseModel):
    node_id: str
    title: str
    video_uri: str
    duration_sec: float = Field(default=10.0, gt=0.0)
    is_terminal: bool = False
    choices: List[ChoiceOption] = Field(default_factory=list)


class BranchGraph(BaseModel):
    graph_id: str
    start_node_id: str
    nodes: List[VideoNode]


class BranchValidationReport(BaseModel):
    valid: bool
    missing_targets: List[str] = Field(default_factory=list)
    unreachable_nodes: List[str] = Field(default_factory=list)
    dead_end_nodes: List[str] = Field(default_factory=list)
    has_cycle: bool = False


class PlaybackState(BaseModel):
    current_node_id: str
    visited_nodes: List[str] = Field(default_factory=list)
    flags: Dict[str, bool] = Field(default_factory=dict)
    is_ended: bool = False


class AdvanceRequest(BaseModel):
    graph: BranchGraph
    state: PlaybackState
    choice_id: str
