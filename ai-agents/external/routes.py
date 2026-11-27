"""FastAPI public router for @workspace/ai-agents."""

from typing import List, Optional
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import StreamingResponse
from internal.agent_registry import format_sse_event, list_llm_providers
from internal.engine import (
    AgentRunStore,
    build_capability_report,
    build_shot_list_plan,
    enhance_prompt,
    list_agent_models,
)
from internal.models import (
    AgentModelSpec,
    AgentRunRecord,
    AgentRunRequest,
    CapabilityReport,
    EnhancePromptRequest,
    EnhancePromptResult,
    LLMProvider,
    ShotListPlan,
)

router = APIRouter(prefix="/api/ai-agents", tags=["ai-agents"])
_DEFAULT_STORE = AgentRunStore(":memory:")


@router.get("/health", response_model=CapabilityReport)
async def health_check() -> CapabilityReport:
    """Report package readiness and installed optional engines."""
    return build_capability_report()


@router.get("/providers")
async def get_providers() -> dict:
    """Report installed LLM & agent SDKs (pydantic-ai, google-genai, openai, anthropic)."""
    return list_llm_providers()


@router.get("/models", response_model=List[AgentModelSpec])
async def get_models(provider: Optional[LLMProvider] = Query(default=None)) -> List[AgentModelSpec]:
    """List supported LLM models and pricing metadata."""
    return list_agent_models(provider=provider)


@router.post("/enhance-prompt", response_model=EnhancePromptResult)
async def enhance_prompt_endpoint(req: EnhancePromptRequest) -> EnhancePromptResult:
    """Enhance a raw prompt with studio task instructions and pacing cues."""
    try:
        return enhance_prompt(req)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc


@router.get("/shot-list/plan", response_model=ShotListPlan)
async def plan_shot_list(
    concept: str,
    num_shots: int = Query(default=3, ge=1, le=20),
    total_duration_sec: float = Query(default=15.0, gt=0.0),
) -> ShotListPlan:
    """Generate a structured shot-list scaffold for a creative concept."""
    return build_shot_list_plan(concept=concept, num_shots=num_shots, total_duration_sec=total_duration_sec)


@router.post("/runs", response_model=AgentRunRecord)
async def create_agent_run(req: AgentRunRequest) -> AgentRunRecord:
    """Record an LLM agent execution in the SQLite WAL run store."""
    return _DEFAULT_STORE.record_run(req)


@router.get("/runs", response_model=List[AgentRunRecord])
async def list_agent_runs(limit: int = Query(default=25, ge=1, le=200)) -> List[AgentRunRecord]:
    """List recent LLM agent runs."""
    return _DEFAULT_STORE.list_runs(limit=limit)


@router.get("/stream/demo")
async def stream_demo(prompt: str = "studio scene") -> StreamingResponse:
    """Stream SSE text-delta events compatible with native EventSource and @ai-sdk/react."""
    async def _gen():
        yield format_sse_event("text-delta", {"delta": f"Planning: {prompt}"})
        yield format_sse_event("finish", {"status": "done"})

    return StreamingResponse(_gen(), media_type="text/event-stream")
