"""Core internal engine for ai-local."""

from __future__ import annotations

import importlib.util
from typing import Dict, List, Optional

from .gpu_probe import probe_runtime_details
from .models import (
    BackendType,
    CapabilityReport,
    ModelRegistryEntry,
    ModelTask,
    VramFitResult,
)
from .registry import ModelRegistry, default_registry
from .runner import LocalInferenceRunner, default_runner

_PROBE_MODULES = [
    "fastapi",
    "pydantic",
    "diffusers",
    "transformers",
    "torch",
    "onnxruntime",
    "onnxruntime_gpu",
]


def probe_engines() -> Dict[str, bool]:
    """Check which optional/core Python engines are installed in the active environment."""
    return {mod: importlib.util.find_spec(mod) is not None for mod in _PROBE_MODULES}


def build_capability_report() -> CapabilityReport:
    return CapabilityReport(available_engines=probe_engines())


def list_local_models(
    task: Optional[ModelTask] = None,
    backend: Optional[BackendType] = None,
) -> List[ModelRegistryEntry]:
    """List local WebGPU/CUDA/ONNX runtime models from the default catalog."""
    return default_registry.list_models(task=task, backend=backend)


def check_vram_fit(
    model_id: str,
    available_vram_mb: Optional[int] = None,
    quantization: Optional[str] = None,
) -> VramFitResult:
    """Check whether a registered local model fits in available GPU VRAM."""
    entry = default_registry.get(model_id)
    if entry is None:
        raise KeyError(f"Model '{model_id}' is not registered.")

    runtime = probe_runtime_details()
    if available_vram_mb is None:
        detected = max((d.total_vram_mb or 0 for d in runtime.devices), default=0)
        available = detected
    else:
        available = available_vram_mb

    required = entry.min_vram_mb
    notes: List[str] = []
    if quantization and quantization != entry.quantization:
        notes.append(
            f"Requested quantization '{quantization}' differs from catalog default '{entry.quantization}'; using catalog VRAM baseline."
        )

    fits = required == 0 or available >= required
    headroom = available - required

    if required == 0:
        rec_backend: BackendType = entry.backend
        notes.append(f"Model runs without dedicated GPU VRAM on '{entry.backend}'.")
    elif fits:
        rec_backend = entry.backend if entry.backend in ("cuda", "onnx-gpu") else runtime.recommended_backend
        notes.append(f"Fits in {available} MB VRAM with {headroom} MB headroom.")
    else:
        rec_backend = "onnx-cpu" if runtime.onnxruntime else "cpu"
        notes.append(
            f"Requires {required} MB VRAM but only {available} MB available; fallback to '{rec_backend}'."
        )

    return VramFitResult(
        model_id=model_id,
        fits=fits,
        required_vram_mb=required,
        available_vram_mb=available,
        headroom_mb=headroom,
        recommended_backend=rec_backend,
        notes=notes,
    )


__all__ = [
    "ModelRegistry",
    "LocalInferenceRunner",
    "build_capability_report",
    "check_vram_fit",
    "default_registry",
    "default_runner",
    "list_local_models",
    "probe_engines",
]
