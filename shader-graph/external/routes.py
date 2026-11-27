"""FastAPI public router for @workspace/shader-graph."""

from fastapi import APIRouter
from internal.engine import compile_shader_graph, get_health
from internal.models import CompiledShader, ShaderGraph, ShaderHealthStatus

router = APIRouter(prefix="/api/shader-graph", tags=["shader-graph"])


@router.get("/health", response_model=ShaderHealthStatus)
async def health_check() -> ShaderHealthStatus:
    """Report shader-graph service status."""
    return get_health()


@router.post("/compile", response_model=CompiledShader)
async def compile_endpoint(graph: ShaderGraph) -> CompiledShader:
    """Validate and compile a ShaderGraph DAG into GLSL ES 3.00."""
    return compile_shader_graph(graph)
