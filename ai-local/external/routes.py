"""FastAPI public router for @workspace/ai-local."""

from __future__ import annotations

from typing import List, Optional

from fastapi import APIRouter, HTTPException, Query

from internal.engine import (
    build_capability_report,
    check_vram_fit,
    default_registry,
    default_runner,
    list_local_models,
)
from internal.gpu_probe import probe_runtime_details
from internal.models import (
    BackendType,
    CapabilityReport,
    InferenceRequest,
    InferenceResponse,
    InferenceStats,
    LoadModelRequest,
    LoadModelResponse,
    ModelRegistryEntry,
    ModelSpec,
    ModelTask,
    RuntimeProbeResult,
    VramFitRequest,
    VramFitResult,
)
from internal.runner import InferenceEngineNotAvailableError

router = APIRouter(prefix="/api/ai-local", tags=["ai-local"])


@router.get("/health", response_model=CapabilityReport)
async def health_check() -> CapabilityReport:
    """Report package readiness and installed optional engines."""
    return build_capability_report()


@router.get("/runtime", response_model=RuntimeProbeResult)
async def runtime_probe() -> RuntimeProbeResult:
    """Inspect local CPU, GPU, CUDA/MPS, ONNX providers, and recommended backend."""
    return probe_runtime_details()


@router.get("/models", response_model=List[ModelRegistryEntry])
async def list_models(
    task: Optional[ModelTask] = Query(default=None),
    backend: Optional[BackendType] = Query(default=None),
) -> List[ModelRegistryEntry]:
    """List registered local open-weight models."""
    return default_registry.list_models(task=task, backend=backend)


@router.post("/models/register", response_model=ModelRegistryEntry)
async def register_model(spec: ModelSpec) -> ModelRegistryEntry:
    """Register or update a local model specification."""
    return default_registry.register(spec)


@router.post("/models/{model_id}/load", response_model=LoadModelResponse)
async def load_model(
    model_id: str,
    body: Optional[LoadModelRequest] = None,
) -> LoadModelResponse:
    """Mark a registered model as loaded on the requested or recommended device."""
    try:
        return default_registry.load_model(model_id, device=body.device if body else None)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/models/{model_id}/unload", response_model=LoadModelResponse)
async def unload_model(model_id: str) -> LoadModelResponse:
    """Unload a registered model and release its device assignment."""
    try:
        return default_registry.unload_model(model_id)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@router.post("/infer", response_model=InferenceResponse)
async def run_inference(request: InferenceRequest) -> InferenceResponse:
    """Execute local inference (or dry-run simulation) against a registered model."""
    try:
        return default_runner.run(request)
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except InferenceEngineNotAvailableError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


@router.get("/stats", response_model=InferenceStats)
async def inference_stats() -> InferenceStats:
    """Return in-memory inference request and loaded-model statistics."""
    return default_runner.stats()


@router.get("/catalog", response_model=List[ModelRegistryEntry])
async def catalog_models(
    task: Optional[ModelTask] = Query(default=None),
    backend: Optional[BackendType] = Query(default=None),
) -> List[ModelRegistryEntry]:
    """List local WebGPU/CUDA/ONNX runtime models from the default catalog."""
    return list_local_models(task=task, backend=backend)


@router.post("/vram-fit", response_model=VramFitResult)
async def vram_fit_check(req: VramFitRequest) -> VramFitResult:
    """Check whether a registered local model fits in available GPU VRAM."""
    try:
        return check_vram_fit(
            model_id=req.model_id,
            available_vram_mb=req.available_vram_mb,
            quantization=req.quantization,
        )
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
