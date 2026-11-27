"""Core internal engine for ai-router: multi-strategy routing, key readiness, and circuit breaker."""

from __future__ import annotations

import importlib.util
import os
from typing import Dict, List

from .models import (
    AITaskModality,
    CapabilityReport,
    ProviderHealthMetrics,
    RouteOutcomeRequest,
    RoutePlanRequest,
    RoutePlanResult,
    RouteTarget,
    RoutingStrategy,
)

_PROBE_MODULES = ["fastapi", "pydantic", "httpx", "litellm", "fal_client", "replicate"]

_PROVIDER_ENV_KEYS: Dict[str, str] = {
    "openai": "OPENAI_API_KEY",
    "anthropic": "ANTHROPIC_API_KEY",
    "google-genai": "GEMINI_API_KEY",
    "fal-client": "FAL_KEY",
    "replicate": "REPLICATE_API_TOKEN",
    "heygen": "HEYGEN_API_KEY",
}

_MODALITY_CANDIDATES: Dict[AITaskModality, List[RouteTarget]] = {
    AITaskModality.LLM: [
        RouteTarget(target="cloud", provider="litellm", model_id="gemini-2.5-flash", estimated_cost_usd=0.001),
        RouteTarget(target="cloud", provider="litellm", model_id="gpt-4o", estimated_cost_usd=0.015),
        RouteTarget(target="local", provider="ai-local", model_id="qwen2.5-14b", estimated_cost_usd=0.0),
    ],
    AITaskModality.IMAGE: [
        RouteTarget(target="local", provider="ai-local", model_id="flux1-schnell", estimated_cost_usd=0.0),
        RouteTarget(target="cloud", provider="fal-client", model_id="fal-ai/flux/dev", estimated_cost_usd=0.025),
        RouteTarget(target="cloud", provider="replicate", model_id="black-forest-labs/flux-dev", estimated_cost_usd=0.03),
    ],
    AITaskModality.VIDEO: [
        RouteTarget(target="cloud", provider="fal-client", model_id="veo-3.1", estimated_cost_usd=0.25),
        RouteTarget(target="cloud", provider="fal-client", model_id="kling-4.0", estimated_cost_usd=0.18),
        RouteTarget(target="local", provider="ai-local", model_id="ltx-2.5", estimated_cost_usd=0.0),
    ],
    AITaskModality.AUDIO: [
        RouteTarget(target="local", provider="ai-local", model_id="kokoro-82m", estimated_cost_usd=0.0),
        RouteTarget(target="local", provider="ai-local", model_id="ace-step-1.5", estimated_cost_usd=0.0),
        RouteTarget(target="cloud", provider="fal-client", model_id="fal-ai/minimax-music", estimated_cost_usd=0.04),
    ],
    AITaskModality.THREE_D: [
        RouteTarget(target="local", provider="ai-local", model_id="trellis", estimated_cost_usd=0.0),
        RouteTarget(target="cloud", provider="fal-client", model_id="meshy-4", estimated_cost_usd=0.12),
        RouteTarget(target="local", provider="ai-local", model_id="triposr", estimated_cost_usd=0.0),
    ],
    AITaskModality.AVATAR: [
        RouteTarget(target="local", provider="ai-local", model_id="musetalk", estimated_cost_usd=0.0),
        RouteTarget(target="cloud", provider="heygen", model_id="heygen-v2", estimated_cost_usd=0.30),
    ],
    AITaskModality.ASR: [
        RouteTarget(target="local", provider="ai-local", model_id="faster-whisper", estimated_cost_usd=0.0),
        RouteTarget(target="local", provider="ai-local", model_id="qwen3-asr", estimated_cost_usd=0.0),
    ],
}


def probe_engines() -> Dict[str, bool]:
    """Check which optional/core Python engines are installed in the active environment."""
    return {mod: importlib.util.find_spec(mod) is not None for mod in _PROBE_MODULES}


def build_capability_report() -> CapabilityReport:
    return CapabilityReport(available_engines=probe_engines())


def check_provider_keys() -> Dict[str, bool]:
    """Check which cloud API keys are configured in environment variables (never returns values)."""
    return {provider: bool(os.environ.get(env_var, "").strip()) for provider, env_var in _PROVIDER_ENV_KEYS.items()}


class RouteHealthTracker:
    """In-memory circuit breaker and latency tracker per AI provider."""

    def __init__(self, failure_threshold: int = 3) -> None:
        self.failure_threshold = failure_threshold
        self._stats: Dict[str, Dict[str, float]] = {}

    def record_outcome(self, req: RouteOutcomeRequest) -> ProviderHealthMetrics:
        entry = self._stats.setdefault(
            req.provider,
            {"total": 0.0, "failures": 0.0, "consecutive_failures": 0.0, "latency_sum": 0.0},
        )
        entry["total"] += 1.0
        entry["latency_sum"] += req.latency_ms
        if req.success:
            entry["consecutive_failures"] = 0.0
        else:
            entry["failures"] += 1.0
            entry["consecutive_failures"] += 1.0
        return self.get_provider_metrics(req.provider)

    def is_circuit_open(self, provider: str) -> bool:
        entry = self._stats.get(provider)
        if not entry:
            return False
        return entry["consecutive_failures"] >= self.failure_threshold

    def get_provider_metrics(self, provider: str) -> ProviderHealthMetrics:
        entry = self._stats.get(
            provider,
            {"total": 0.0, "failures": 0.0, "consecutive_failures": 0.0, "latency_sum": 0.0},
        )
        total = int(entry["total"])
        avg_lat = round(entry["latency_sum"] / total, 2) if total > 0 else 0.0
        return ProviderHealthMetrics(
            provider=provider,
            total_calls=total,
            failures=int(entry["failures"]),
            consecutive_failures=int(entry["consecutive_failures"]),
            circuit_open=self.is_circuit_open(provider),
            avg_latency_ms=avg_lat,
        )

    def list_metrics(self) -> List[ProviderHealthMetrics]:
        return [self.get_provider_metrics(p) for p in sorted(self._stats)]


def plan_route(req: RoutePlanRequest, tracker: RouteHealthTracker | None = None) -> RoutePlanResult:
    """Select primary and fallback targets for an AI modality and routing strategy."""
    candidates = list(_MODALITY_CANDIDATES[req.modality])
    if not req.allow_cloud:
        candidates = [c for c in candidates if c.target == "local"]
    if not candidates:
        raise ValueError(f"No available routes for modality '{req.modality.value}' with allow_cloud={req.allow_cloud}.")

    if req.strategy == RoutingStrategy.LOCAL_FIRST:
        candidates.sort(key=lambda c: (0 if c.target == "local" else 1, c.estimated_cost_usd))
    elif req.strategy == RoutingStrategy.COST_OPTIMIZED:
        candidates.sort(key=lambda c: c.estimated_cost_usd)
    elif req.strategy == RoutingStrategy.LOW_LATENCY:
        candidates.sort(key=lambda c: (0 if c.target == "cloud" else 1, c.estimated_cost_usd))

    if tracker is not None:
        healthy = [c for c in candidates if not tracker.is_circuit_open(c.provider)]
        if healthy:
            candidates = healthy

    primary = candidates[0]
    fallbacks = candidates[1:]
    reason = f"Selected {primary.provider} ({primary.model_id}) using {req.strategy.value} strategy."
    return RoutePlanResult(
        modality=req.modality,
        strategy=req.strategy,
        primary=primary,
        fallbacks=fallbacks,
        reason=reason,
    )
