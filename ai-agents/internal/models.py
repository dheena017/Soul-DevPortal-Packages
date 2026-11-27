"""Pydantic schemas for ai-agents."""

from enum import Enum
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class LLMProvider(str, Enum):
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GEMINI = "google-genai"


class PromptTaskType(str, Enum):
    SCRIPTWRITING = "scriptwriting"
    SHOT_LIST = "shot_list"
    VIDEO_PROMPT = "video_prompt"
    IMAGE_PROMPT = "image_prompt"
    GENERAL = "general"


class CapabilityReport(BaseModel):
    package: str = "ai-agents"
    domain: str = "0. Core AI Orchestration"
    available_engines: Dict[str, bool]
    local_models: List[str] = Field(default_factory=list)
    cloud_apis: List[str] = ["OpenAI", "Anthropic", "Google Gemini"]


class AgentModelSpec(BaseModel):
    id: str
    provider: LLMProvider
    display_name: str
    context_window: int
    supports_structured_json: bool = True
    supports_vision: bool = True
    input_cost_per_1m: float
    output_cost_per_1m: float


class EnhancePromptRequest(BaseModel):
    prompt: str = Field(min_length=1)
    task_type: PromptTaskType = PromptTaskType.GENERAL
    tone: str = "cinematic"
    target_duration_sec: Optional[int] = Field(default=None, ge=1, le=600)


class EnhancePromptResult(BaseModel):
    original_prompt: str
    enhanced_prompt: str
    system_instruction: str
    task_type: PromptTaskType


class ShotItem(BaseModel):
    shot_number: int
    camera_angle: str
    visual_description: str
    duration_sec: float
    audio_cue: str = ""


class ShotListPlan(BaseModel):
    title: str
    total_duration_sec: float
    shots: List[ShotItem]


class AgentRunRequest(BaseModel):
    agent_role: str = "scriptwriter"
    model_id: str = "gemini-2.5-flash"
    prompt: str = Field(min_length=1)
    output_json: Optional[Dict[str, Any]] = None
    tokens_used: int = Field(default=0, ge=0)
    latency_ms: float = Field(default=0.0, ge=0.0)


class AgentRunRecord(BaseModel):
    run_id: str
    agent_role: str
    model_id: str
    prompt: str
    output_json: Optional[Dict[str, Any]] = None
    tokens_used: int
    latency_ms: float
    created_at: str
