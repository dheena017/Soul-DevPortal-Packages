"""Pydantic schemas for image-maker."""

from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field

SamplerName = Literal["euler", "euler_a", "dpmpp_2m", "ddim"]
SchedulerName = Literal["normal", "karras", "sgm_uniform", "simple"]
ModelPreset = Literal["flux1-dev", "flux1-schnell", "sdxl-base"]


class GenerationPrompt(BaseModel):
    positive: str = Field(..., min_length=1)
    negative: str = ""
    width: int = Field(default=1024, ge=256, le=2048)
    height: int = Field(default=1024, ge=256, le=2048)
    steps: int = Field(default=20, ge=1, le=150)
    cfg_scale: float = Field(default=3.5, ge=1.0, le=30.0)
    seed: int = Field(default=42, ge=0)
    sampler: SamplerName = "euler"
    scheduler: SchedulerName = "simple"
    model_preset: ModelPreset = "flux1-dev"


class ComfyWorkflowSpec(BaseModel):
    model_preset: ModelPreset
    prompt_graph: Dict[str, Any]
    estimated_vram_gb: float
    warnings: List[str] = Field(default_factory=list)


class CanvasLayer(BaseModel):
    id: str = Field(..., min_length=1)
    kind: Literal["rect", "text", "image"]
    x: float = 0.0
    y: float = 0.0
    width: float = Field(default=100.0, gt=0.0)
    height: float = Field(default=100.0, gt=0.0)
    content: str = ""
    fill: str = "#ffffff"


class CanvasComposition(BaseModel):
    width: int = Field(default=1024, ge=16, le=8192)
    height: int = Field(default=1024, ge=16, le=8192)
    background: str = "#111827"
    layers: List[CanvasLayer] = Field(default_factory=list)
