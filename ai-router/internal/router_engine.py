"""Unified local-vs-cloud AI routing policy for @workspace/ai-router."""

from __future__ import annotations

import importlib.util
from typing import Dict


def resolve_route(task: str, prefer_local: bool = False) -> Dict[str, str]:
    """Select execution target ('local' or 'cloud') for a given AI task."""
    has_torch = importlib.util.find_spec("torch") is not None
    has_fal = importlib.util.find_spec("fal_client") is not None
    has_litellm = importlib.util.find_spec("litellm") is not None

    if prefer_local and has_torch:
        return {"task": task, "target": "local", "provider": "ai-local"}
    if has_fal and task in {"video", "image", "3d", "avatar"}:
        return {"task": task, "target": "cloud", "provider": "fal-client"}
    if has_litellm:
        return {"task": task, "target": "cloud", "provider": "litellm"}
    return {"task": task, "target": "local" if has_torch else "unconfigured", "provider": "none"}
