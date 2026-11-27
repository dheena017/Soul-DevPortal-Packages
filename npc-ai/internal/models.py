"""Pydantic schemas for npc-ai."""

from typing import Dict, List, Literal, Optional, Union
from pydantic import BaseModel, Field

BTNodeKind = Literal["sequence", "selector", "inverter", "condition", "action"]
BTNodeStatus = Literal["SUCCESS", "FAILURE", "RUNNING"]
CompareOp = Literal["eq", "neq", "gt", "lt", "gte", "lte"]
BlackboardValue = Union[float, int, bool, str]


class Blackboard(BaseModel):
    values: Dict[str, BlackboardValue] = Field(default_factory=dict)


class BTNode(BaseModel):
    id: str
    kind: BTNodeKind
    key: Optional[str] = None
    expected: Optional[BlackboardValue] = None
    op: CompareOp = "eq"
    set_key: Optional[str] = None
    set_value: Optional[BlackboardValue] = None
    children: List["BTNode"] = Field(default_factory=list)


class BTTickRequest(BaseModel):
    root: BTNode
    blackboard: Blackboard = Field(default_factory=Blackboard)


class BTTickResult(BaseModel):
    status: BTNodeStatus
    executed_nodes: List[str] = Field(default_factory=list)
    blackboard: Blackboard


class UtilityAction(BaseModel):
    name: str
    weights: Dict[str, float]


class UtilitySelectRequest(BaseModel):
    actions: List[UtilityAction]
    blackboard: Blackboard


class UtilitySelectResult(BaseModel):
    selected_action: Optional[str]
    scores: Dict[str, float]


class NpcAIHealthStatus(BaseModel):
    package: str = "npc-ai"
    domain: str = "11. Game & 3D"
    status: Literal["ok"] = "ok"
    architectures: List[str] = Field(default_factory=lambda: ["behavior-tree", "utility-ai"])
