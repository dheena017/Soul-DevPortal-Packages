"""FastAPI public router for @workspace/node-pipelines."""

from fastapi import APIRouter, HTTPException
from internal.engine import build_execution_plan, validate_and_sort_pipeline
from internal.models import ExecutionPlan, PipelineGraph, ValidationResult

router = APIRouter(prefix="/api/node-pipelines", tags=["node-pipelines"])


@router.post("/validate", response_model=ValidationResult)
async def validate_endpoint(graph: PipelineGraph) -> ValidationResult:
    """Validate a visual node pipeline DAG and return topological order or cycle nodes."""
    return validate_and_sort_pipeline(graph)


@router.post("/plan", response_model=ExecutionPlan)
async def plan_endpoint(graph: PipelineGraph) -> ExecutionPlan:
    """Build a staged parallel execution plan for a valid DAG."""
    try:
        return build_execution_plan(graph)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
