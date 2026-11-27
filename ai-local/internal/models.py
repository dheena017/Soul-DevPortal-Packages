"""Pydantic schemas for ai-local."""

from __future__ import annotations

from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field

BackendType = Literal["cuda", "mps", "onnx-gpu", "onnx-cpu", "cpu", "webgpu", "wasm"]
ModelTask = Literal[
    "text-generation",
    "embeddings",
    "classification",
    "image-generation",
    "speech-to-text",
    "vision",
]
ModelStatus = Literal["available", "loaded", "unloaded"]


class CapabilityReport(BaseModel):
    package: str = "ai-local"
    domain: str = "0. Core AI Orchestration"
    available_engines: Dict[str, bool]
    local_models: List[str] = ["WebGPU/WASM", "PyTorch", "ONNX Runtime GPU"]
    cloud_apis: List[str] = []


class DeviceInfo(BaseModel):
    index: int
    name: str
    total_vram_mb: Optional[int] = None
    compute_capability: Optional[str] = None


class RuntimeProbeResult(BaseModel):
    torch: bool = False
    torch_version: Optional[str] = None
    cuda_available: bool = False
    mps_available: bool = False
    diffusers: bool = False
    transformers: bool = False
    onnxruntime: bool = False
    onnxruntime_gpu: bool = False
    onnx_providers: List[str] = Field(default_factory=list)
    cpu_count: int = 1
    platform: str = ""
    python_version: str = ""
    devices: List[DeviceInfo] = Field(default_factory=list)
    recommended_backend: BackendType = "cpu"


class ModelSpec(BaseModel):
    id: str = Field(..., min_length=1)
    name: str = Field(..., min_length=1)
    task: ModelTask
    backend: BackendType = "cpu"
    format: str = "safetensors"
    size_mb: int = Field(default=0, ge=0)
    min_vram_mb: int = Field(default=0, ge=0)
    quantization: Optional[str] = None
    source: str = "huggingface"
    tags: List[str] = Field(default_factory=list)


class ModelRegistryEntry(ModelSpec):
    status: ModelStatus = "available"
    loaded_device: Optional[str] = None
    loaded_at: Optional[str] = None


class LoadModelRequest(BaseModel):
    device: Optional[str] = None


class LoadModelResponse(BaseModel):
    model_id: str
    status: ModelStatus
    device: Optional[str] = None
    message: str


class InferenceRequest(BaseModel):
    model_id: str = Field(..., min_length=1)
    task: Optional[ModelTask] = None
    prompt: Optional[str] = None
    inputs: Optional[List[str]] = None
    max_tokens: int = Field(default=256, ge=1, le=8192)
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    parameters: Dict[str, Any] = Field(default_factory=dict)
    dry_run: bool = False


class InferenceResponse(BaseModel):
    model_id: str
    task: ModelTask
    backend: BackendType
    output: Any
    latency_ms: float
    dry_run: bool = False
    metadata: Dict[str, Any] = Field(default_factory=dict)


class InferenceStats(BaseModel):
    total_requests: int = 0
    dry_run_requests: int = 0
    avg_latency_ms: float = 0.0
    loaded_models: List[str] = Field(default_factory=list)
    registered_models: int = 0


class VramFitRequest(BaseModel):
    model_id: str = Field(..., min_length=1)
    available_vram_mb: Optional[int] = Field(default=None, ge=0)
    quantization: Optional[str] = None


class VramFitResult(BaseModel):
    model_id: str
    fits: bool
    required_vram_mb: int
    available_vram_mb: int
    headroom_mb: int
    recommended_backend: BackendType
    notes: List[str] = Field(default_factory=list)
