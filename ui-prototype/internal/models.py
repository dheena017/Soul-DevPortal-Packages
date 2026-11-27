"""Pydantic schemas for ui-prototype."""

from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field

LayoutKind = Literal["stack", "grid", "flex"]
IssueSeverity = Literal["error", "warning"]


class ComponentNode(BaseModel):
    id: str
    component_type: str
    layout: LayoutKind = "stack"
    props: Dict[str, Any] = Field(default_factory=dict)
    on_click_target: Optional[str] = None
    children: List["ComponentNode"] = Field(default_factory=list)


class ScreenTransition(BaseModel):
    from_screen: str
    to_screen: str
    trigger_node_id: str
    action: Literal["push", "replace", "modal"] = "push"


class PrototypeScreen(BaseModel):
    id: str
    name: str
    route: str
    viewport_width: int = 1280
    viewport_height: int = 800
    root: ComponentNode


class PrototypeFlow(BaseModel):
    id: str
    name: str
    entry_screen_id: str
    screens: List[PrototypeScreen]
    transitions: List[ScreenTransition] = Field(default_factory=list)


class ValidationIssue(BaseModel):
    severity: IssueSeverity
    node_id: str
    message: str


class PrototypeValidationReport(BaseModel):
    valid: bool
    screen_count: int
    node_count: int
    issues: List[ValidationIssue] = Field(default_factory=list)


class FlowGraphResponse(BaseModel):
    flow_id: str
    entry_screen_id: str
    adjacency: Dict[str, List[str]]


class PrototypeHealthStatus(BaseModel):
    package: str = "ui-prototype"
    domain: str = "10. Design Systems & UI"
    status: Literal["ok"] = "ok"
