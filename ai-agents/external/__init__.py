"""Public facade for workspace-ai-agents."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.agent_registry import format_sse_event, list_llm_providers  # noqa: E402
from internal.engine import (  # noqa: E402
    AgentRunStore,
    build_capability_report as get_capabilities,
    build_shot_list_plan,
    enhance_prompt,
    extract_structured_json,
    list_agent_models,
)
from internal.models import (  # noqa: E402
    AgentModelSpec,
    AgentRunRecord,
    AgentRunRequest,
    CapabilityReport,
    EnhancePromptRequest,
    EnhancePromptResult,
    LLMProvider,
    PromptTaskType,
    ShotItem,
    ShotListPlan,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AgentModelSpec",
    "AgentRunRecord",
    "AgentRunRequest",
    "AgentRunStore",
    "CapabilityReport",
    "EnhancePromptRequest",
    "EnhancePromptResult",
    "LLMProvider",
    "PromptTaskType",
    "ShotItem",
    "ShotListPlan",
    "build_shot_list_plan",
    "enhance_prompt",
    "extract_structured_json",
    "format_sse_event",
    "get_capabilities",
    "list_agent_models",
    "list_llm_providers",
    "router",
]
