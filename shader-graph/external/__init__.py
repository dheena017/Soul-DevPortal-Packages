"""Public facade for workspace-shader-graph."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import compile_shader_graph, get_health  # noqa: E402
from internal.models import (  # noqa: E402
    CompiledShader,
    ShaderEdge,
    ShaderGraph,
    ShaderHealthStatus,
    ShaderNode,
    ShaderOp,
    ShaderPortType,
)
from external.routes import router  # noqa: E402

__all__ = [
    "CompiledShader",
    "ShaderEdge",
    "ShaderGraph",
    "ShaderHealthStatus",
    "ShaderNode",
    "ShaderOp",
    "ShaderPortType",
    "compile_shader_graph",
    "get_health",
    "router",
]
