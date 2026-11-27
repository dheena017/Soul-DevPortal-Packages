"""Pydantic schemas for ui-export."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field

ExportTarget = Literal["react-tsx", "html-css", "vue-sfc"]


class UINode(BaseModel):
    tag: str = "div"
    id: Optional[str] = None
    class_names: List[str] = Field(default_factory=list)
    text: Optional[str] = None
    props: Dict[str, str] = Field(default_factory=dict)
    children: List["UINode"] = Field(default_factory=list)


class ExportRequest(BaseModel):
    component_name: str = "GeneratedView"
    target: ExportTarget = "react-tsx"
    root: UINode
    include_styles: bool = True


class ExportedArtifact(BaseModel):
    component_name: str
    target: ExportTarget
    file_extension: str
    code: str
    line_count: int


class ExportHealthStatus(BaseModel):
    package: str = "ui-export"
    domain: str = "10. Design Systems & UI"
    status: Literal["ok"] = "ok"
    targets: List[ExportTarget] = Field(
        default_factory=lambda: ["react-tsx", "html-css", "vue-sfc"]
    )
