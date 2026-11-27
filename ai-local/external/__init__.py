"""Public facade for workspace-ai-local."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    LocalInferenceRunner,
    ModelRegistry,
    build_capability_report as get_capabilities,
    check_vram_fit,
    default_registry,
    default_runner,
    list_local_models,
)
from internal.gpu_probe import (  # noqa: E402
    probe_local_runtime,
    probe_runtime_details,
    recommend_backend,
)
from internal.models import (  # noqa: E402
    BackendType,
    CapabilityReport,
    DeviceInfo,
    InferenceRequest,
    InferenceResponse,
    InferenceStats,
    LoadModelRequest,
    LoadModelResponse,
    ModelRegistryEntry,
    ModelSpec,
    ModelStatus,
    ModelTask,
    RuntimeProbeResult,
    VramFitRequest,
    VramFitResult,
)
from internal.runner import InferenceEngineNotAvailableError  # noqa: E402
from external.routes import router  # noqa: E402

__all__ = [
    "BackendType",
    "CapabilityReport",
    "DeviceInfo",
    "InferenceEngineNotAvailableError",
    "InferenceRequest",
    "InferenceResponse",
    "InferenceStats",
    "LoadModelRequest",
    "LoadModelResponse",
    "LocalInferenceRunner",
    "ModelRegistry",
    "ModelRegistryEntry",
    "ModelSpec",
    "ModelStatus",
    "ModelTask",
    "RuntimeProbeResult",
    "VramFitRequest",
    "VramFitResult",
    "check_vram_fit",
    "default_registry",
    "default_runner",
    "get_capabilities",
    "list_local_models",
    "probe_local_runtime",
    "probe_runtime_details",
    "recommend_backend",
    "router",
]
