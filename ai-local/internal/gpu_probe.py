"""Local GPU & ONNX capability prober for @workspace/ai-local."""

from __future__ import annotations

import importlib.util
import os
import platform
import sys
from typing import Any, Dict, List

from .models import BackendType, DeviceInfo, RuntimeProbeResult


def recommend_backend(
    cuda_available: bool,
    mps_available: bool,
    onnx_providers: List[str],
    has_onnxruntime: bool,
) -> BackendType:
    """Select the highest-priority local execution backend."""
    if cuda_available:
        return "cuda"
    if mps_available:
        return "mps"
    if "CUDAExecutionProvider" in onnx_providers or "DmlExecutionProvider" in onnx_providers:
        return "onnx-gpu"
    if has_onnxruntime:
        return "onnx-cpu"
    return "cpu"


def probe_runtime_details() -> RuntimeProbeResult:
    """Inspect local CPU, PyTorch/CUDA/MPS, Diffusers, Transformers, and ONNX Runtime."""
    has_torch = importlib.util.find_spec("torch") is not None
    has_diffusers = importlib.util.find_spec("diffusers") is not None
    has_transformers = importlib.util.find_spec("transformers") is not None
    has_ort = importlib.util.find_spec("onnxruntime") is not None
    has_ort_gpu = importlib.util.find_spec("onnxruntime_gpu") is not None

    torch_version = None
    cuda_available = False
    mps_available = False
    devices: List[DeviceInfo] = []

    if has_torch:
        try:
            import torch  # type: ignore

            torch_version = getattr(torch, "__version__", None)
            cuda_available = bool(torch.cuda.is_available())
            mps_backend = getattr(getattr(torch, "backends", None), "mps", None)
            mps_available = bool(mps_backend is not None and mps_backend.is_available())

            if cuda_available:
                count = int(torch.cuda.device_count())
                for idx in range(count):
                    props = torch.cuda.get_device_properties(idx)
                    vram_mb = int(getattr(props, "total_memory", 0) // (1024 * 1024))
                    major = getattr(props, "major", None)
                    minor = getattr(props, "minor", None)
                    cc = f"{major}.{minor}" if major is not None and minor is not None else None
                    devices.append(
                        DeviceInfo(
                            index=idx,
                            name=str(getattr(props, "name", f"cuda:{idx}")),
                            total_vram_mb=vram_mb,
                            compute_capability=cc,
                        )
                    )
        except Exception:
            cuda_available = False
            mps_available = False

    onnx_providers: List[str] = []
    if has_ort or has_ort_gpu:
        try:
            import onnxruntime as ort  # type: ignore

            onnx_providers = list(ort.get_available_providers())
        except Exception:
            onnx_providers = []

    recommended = recommend_backend(
        cuda_available=cuda_available,
        mps_available=mps_available,
        onnx_providers=onnx_providers,
        has_onnxruntime=has_ort or has_ort_gpu,
    )

    return RuntimeProbeResult(
        torch=has_torch,
        torch_version=torch_version,
        cuda_available=cuda_available,
        mps_available=mps_available,
        diffusers=has_diffusers,
        transformers=has_transformers,
        onnxruntime=has_ort,
        onnxruntime_gpu=has_ort_gpu,
        onnx_providers=onnx_providers,
        cpu_count=os.cpu_count() or 1,
        platform=f"{platform.system()} {platform.machine()}".strip(),
        python_version=sys.version.split()[0],
        devices=devices,
        recommended_backend=recommended,
    )


def probe_local_runtime() -> Dict[str, Any]:
    """Safely inspect local PyTorch/CUDA, Diffusers, Transformers, and ONNX Runtime."""
    return probe_runtime_details().model_dump()
