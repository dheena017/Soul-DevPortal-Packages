"""Core DAG validator and GLSL ES 3.00 fragment shader compiler for shader-graph."""

from collections import deque
from typing import Dict, List
from .models import CompiledShader, ShaderGraph, ShaderHealthStatus, ShaderNode


def _format_const(node: ShaderNode) -> str:
    val = node.params.get("value", 1.0)
    if node.output_type == "float":
        num = float(val[0]) if isinstance(val, list) else float(val)  # type: ignore[arg-type]
        return f"{num:.4f}"
    if isinstance(val, list):
        comps = ", ".join(f"{float(x):.4f}" for x in val)
        return f"{node.output_type}({comps})"
    return f"{node.output_type}({float(val):.4f})"


def compile_shader_graph(graph: ShaderGraph) -> CompiledShader:
    """Topologically sort a shader DAG, detect cycles, and emit GLSL ES 3.00."""
    node_map: Dict[str, ShaderNode] = {n.id: n for n in graph.nodes}
    errors: List[str] = []

    if len(node_map) != len(graph.nodes):
        errors.append("Duplicate node IDs detected in shader graph.")

    in_degree: Dict[str, int] = {nid: 0 for nid in node_map}
    adj: Dict[str, List[str]] = {nid: [] for nid in node_map}
    inputs_by_node: Dict[str, Dict[str, str]] = {nid: {} for nid in node_map}

    for edge in graph.edges:
        if edge.from_node not in node_map or edge.to_node not in node_map:
            errors.append(f"Edge '{edge.from_node} -> {edge.to_node}' references unknown node.")
            continue
        adj[edge.from_node].append(edge.to_node)
        in_degree[edge.to_node] += 1
        inputs_by_node[edge.to_node][edge.to_port] = edge.from_node

    if errors:
        return CompiledShader(name=graph.name, valid=False, errors=errors)

    queue = deque(nid for nid, deg in in_degree.items() if deg == 0)
    topo: List[str] = []
    while queue:
        curr = queue.popleft()
        topo.append(curr)
        for nxt in adj[curr]:
            in_degree[nxt] -= 1
            if in_degree[nxt] == 0:
                queue.append(nxt)

    if len(topo) != len(node_map):
        return CompiledShader(
            name=graph.name,
            valid=False,
            errors=["Cycle detected in shader graph; DAG required."],
        )

    lines: List[str] = [
        "#version 300 es",
        "precision highp float;",
        "in vec2 vUv;",
        "uniform float uTime;",
        "out vec4 fragColor;",
        "",
        "void main() {",
    ]
    var_names: Dict[str, str] = {}
    output_expr = "vec4(0.0, 0.0, 0.0, 1.0)"

    for idx, nid in enumerate(topo):
        node = node_map[nid]
        vname = f"n_{idx}"
        var_names[nid] = vname
        in_ports = inputs_by_node[nid]

        if node.op == "input":
            src = str(node.params.get("semantic", "vUv"))
            if src == "time":
                lines.append(f"  float {vname} = uTime;")
            elif node.output_type == "vec3":
                lines.append(f"  vec3 {vname} = vec3(vUv, 0.5);")
            else:
                lines.append(f"  vec2 {vname} = vUv;")
        elif node.op == "const":
            lines.append(f"  {node.output_type} {vname} = {_format_const(node)};")
        elif node.op == "add":
            a = var_names.get(in_ports.get("a", ""), "0.0")
            b = var_names.get(in_ports.get("b", ""), "0.0")
            lines.append(f"  {node.output_type} {vname} = ({a} + {b});")
        elif node.op == "mul":
            a = var_names.get(in_ports.get("a", ""), "1.0")
            b = var_names.get(in_ports.get("b", ""), "1.0")
            lines.append(f"  {node.output_type} {vname} = ({a} * {b});")
        elif node.op == "mix":
            a = var_names.get(in_ports.get("a", ""), "vec3(0.0)")
            b = var_names.get(in_ports.get("b", ""), "vec3(1.0)")
            t = var_names.get(in_ports.get("t", ""), "0.5")
            lines.append(f"  {node.output_type} {vname} = mix({a}, {b}, {t});")
        elif node.op == "sin":
            a = var_names.get(in_ports.get("a", ""), "uTime")
            lines.append(f"  {node.output_type} {vname} = sin({a});")
        elif node.op == "normalize":
            a = var_names.get(in_ports.get("a", ""), "vec3(0.0, 0.0, 1.0)")
            lines.append(f"  {node.output_type} {vname} = normalize({a});")
        elif node.op == "output":
            color_in = var_names.get(in_ports.get("color", in_ports.get("a", "")), "")
            if color_in:
                src_node = node_map.get(in_ports.get("color", in_ports.get("a", "")))
                if src_node and src_node.output_type == "vec4":
                    output_expr = color_in
                elif src_node and src_node.output_type == "vec3":
                    output_expr = f"vec4({color_in}, 1.0)"
                else:
                    output_expr = f"vec4(vec3({color_in}), 1.0)"

    lines.append(f"  fragColor = {output_expr};")
    lines.append("}")
    return CompiledShader(
        name=graph.name,
        valid=True,
        topological_order=topo,
        glsl_fragment="\n".join(lines),
    )


def get_health() -> ShaderHealthStatus:
    """Return service health metadata for shader-graph."""
    return ShaderHealthStatus()
