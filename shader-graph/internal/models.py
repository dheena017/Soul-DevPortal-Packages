"""Pydantic schemas for shader-graph."""

from typing import Dict, List, Literal, Union
from pydantic import BaseModel, Field

ShaderPortType = Literal["float", "vec2", "vec3", "vec4"]
ShaderOp = Literal["input", "const", "add", "mul", "mix", "sin", "normalize", "output"]


class ShaderNode(BaseModel):
    id: str
    op: ShaderOp
    output_type: ShaderPortType = "vec3"
    params: Dict[str, Union[float, List[float], str]] = Field(default_factory=dict)


class ShaderEdge(BaseModel):
    from_node: str
    from_port: str = "out"
    to_node: str
    to_port: str = "a"


class ShaderGraph(BaseModel):
    name: str = "CustomShader"
    nodes: List[ShaderNode]
    edges: List[ShaderEdge] = Field(default_factory=list)


class CompiledShader(BaseModel):
    name: str
    valid: bool
    topological_order: List[str] = Field(default_factory=list)
    glsl_fragment: str = ""
    errors: List[str] = Field(default_factory=list)


class ShaderHealthStatus(BaseModel):
    package: str = "shader-graph"
    domain: str = "11. Game & 3D"
    status: Literal["ok"] = "ok"
    target_glsl: str = "300 es"
