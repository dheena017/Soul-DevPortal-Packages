"""Isolated internal unit tests for shader-graph."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compile_shader_graph
from internal.models import ShaderEdge, ShaderGraph, ShaderNode


def test_compile_valid_shader_dag() -> None:
    graph = ShaderGraph(
        name="Pulse",
        nodes=[
            ShaderNode(id="time", op="input", output_type="float", params={"semantic": "time"}),
            ShaderNode(id="wave", op="sin", output_type="float"),
            ShaderNode(id="c1", op="const", output_type="vec3", params={"value": [0.1, 0.2, 0.8]}),
            ShaderNode(id="c2", op="const", output_type="vec3", params={"value": [0.9, 0.3, 0.2]}),
            ShaderNode(id="blend", op="mix", output_type="vec3"),
            ShaderNode(id="out", op="output", output_type="vec4"),
        ],
        edges=[
            ShaderEdge(from_node="time", to_node="wave", to_port="a"),
            ShaderEdge(from_node="c1", to_node="blend", to_port="a"),
            ShaderEdge(from_node="c2", to_node="blend", to_port="b"),
            ShaderEdge(from_node="wave", to_node="blend", to_port="t"),
            ShaderEdge(from_node="blend", to_node="out", to_port="color"),
        ],
    )
    res = compile_shader_graph(graph)
    assert res.valid is True
    assert "#version 300 es" in res.glsl_fragment
    assert "mix(" in res.glsl_fragment
    assert res.topological_order[-1] == "out"


def test_cycle_detection() -> None:
    cyclic = ShaderGraph(
        name="Cyclic",
        nodes=[
            ShaderNode(id="a", op="add", output_type="float"),
            ShaderNode(id="b", op="mul", output_type="float"),
        ],
        edges=[
            ShaderEdge(from_node="a", to_node="b", to_port="a"),
            ShaderEdge(from_node="b", to_node="a", to_port="a"),
        ],
    )
    res = compile_shader_graph(cyclic)
    assert res.valid is False
    assert any("Cycle detected" in e for e in res.errors)


if __name__ == "__main__":
    test_compile_valid_shader_dag()
    test_cycle_detection()
    print("OK internal: shader-graph")
