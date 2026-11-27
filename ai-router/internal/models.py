"""Pydantic schemas for ai-router."""

from enum import Enum
from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class AITaskModality(str, Enum):
    LLM = "llm"
    IMAGE = "image"
    VIDEO = "video"
    AUDIO = "audio"
    THREE_D = "3d"
    AVATAR = "avatar"
    ASR = "asr"


class RoutingStrategy(str, Enum):
    COST_OPTIMIZED = "cost_optimized"
    QUALITY_FIRST = "quality_first"
    LOCAL_FIRST = "local_first"
    LOW_LATENCY = "low_latency"


class CapabilityReport(BaseModel):
    package: str = "ai-router"
    domain: str = "0. Core AI Orchestration"
    available_engines: Dict[str, bool]
    local_models: List[str] = Field(default_factory=list)
    cloud_apis: List[str] = ["LiteLLM", "fal.ai", "Replicate"]


class RoutePlanRequest(BaseModel):
    modality: AITaskModality
    strategy: RoutingStrategy = RoutingStrategy.QUALITY_FIRST
    max_vram_gb: float = Field(default=0.0, ge=0.0)
    allow_cloud: bool = True


class RouteTarget(BaseModel):
    target: str
    provider: str
    model_id: str
    estimated_cost_usd: float


class RoutePlanResult(BaseModel):
    modality: AITaskModality
    strategy: RoutingStrategy
    primary: RouteTarget
    fallbacks: List[RouteTarget] = Field(default_factory=list)
    reason: str


class RouteOutcomeRequest(BaseModel):
    provider: str
    success: bool
    latency_ms: float = Field(default=0.0, ge=0.0)


class ProviderHealthMetrics(BaseModel):
    provider: str
    total_calls: int
    failures: int
    consecutive_failures: int
    circuit_open: bool
    avg_latency_ms: float
