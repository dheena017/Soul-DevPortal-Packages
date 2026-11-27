"""LLM agent provider registry and SSE framing for @workspace/ai-agents."""

from __future__ import annotations

import importlib.util
import json
from typing import Any, Dict

_LLM_PROVIDERS = {
    "pydantic_ai": "pydantic-ai",
    "google.genai": "google-genai",
    "openai": "openai",
    "anthropic": "anthropic",
}


def list_llm_providers() -> Dict[str, bool]:
    """Return installation status of supported LLM & agent SDKs."""
    return {
        label: importlib.util.find_spec(mod.split(".")[0]) is not None
        for mod, label in _LLM_PROVIDERS.items()
    }


def format_sse_event(event: str, data: Dict[str, Any]) -> str:
    """Format a Server-Sent Event payload for FastAPI StreamingResponse."""
    return f"event: {event}\ndata: {json.dumps(data)}\n\n"
