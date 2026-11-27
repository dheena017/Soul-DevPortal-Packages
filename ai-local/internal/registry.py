"""Local open-weight model registry and lifecycle manager for @workspace/ai-local."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Dict, List, Optional

from .gpu_probe import probe_runtime_details
from .models import (
    BackendType,
    LoadModelResponse,
    ModelRegistryEntry,
    ModelSpec,
    ModelTask,
)

DEFAULT_MODELS: List[ModelSpec] = [
    ModelSpec(
        id="qwen2.5-3b-instruct",
        name="Qwen 2.5 3B Instruct",
        task="text-generation",
        backend="cuda",
        format="safetensors",
        size_mb=6200,
        min_vram_mb=4096,
        quantization="q4_k_m",
        source="huggingface:Qwen/Qwen2.5-3B-Instruct",
        tags=["chat", "instruct", "open-weight"],
    ),
    ModelSpec(
        id="bge-small-en-v1.5",
        name="BGE Small EN v1.5",
        task="embeddings",
        backend="onnx-cpu",
        format="onnx",
        size_mb=130,
        min_vram_mb=0,
        quantization="fp16",
        source="huggingface:BAAI/bge-small-en-v1.5",
        tags=["embeddings", "rag", "lightweight"],
    ),
    ModelSpec(
        id="all-minilm-l6-v2-webgpu",
        name="all-MiniLM-L6-v2 (WebGPU/WASM)",
        task="embeddings",
        backend="webgpu",
        format="onnx",
        size_mb=90,
        min_vram_mb=0,
        quantization="q8",
        source="huggingface:Xenova/all-MiniLM-L6-v2",
        tags=["browser", "webgpu", "wasm", "embeddings"],
    ),
    ModelSpec(
        id="sdxl-turbo-local",
        name="SDXL Turbo",
        task="image-generation",
        backend="cuda",
        format="safetensors",
        size_mb=6900,
        min_vram_mb=8192,
        quantization="fp16",
        source="huggingface:stabilityai/sdxl-turbo",
        tags=["diffusion", "image", "fast"],
    ),
    ModelSpec(
        id="whisper-small-onnx",
        name="Whisper Small (ONNX)",
        task="speech-to-text",
        backend="onnx-gpu",
        format="onnx",
        size_mb=480,
        min_vram_mb=1024,
        quantization="fp16",
        source="huggingface:openai/whisper-small",
        tags=["audio", "asr", "transcription"],
    ),
]


class ModelRegistry:
    """In-memory registry tracking available and loaded local models."""

    def __init__(self, seed_defaults: bool = True) -> None:
        self._models: Dict[str, ModelRegistryEntry] = {}
        if seed_defaults:
            for spec in DEFAULT_MODELS:
                self.register(spec)

    def register(self, spec: ModelSpec) -> ModelRegistryEntry:
        """Register or update a model specification in the local registry."""
        existing = self._models.get(spec.id)
        entry = ModelRegistryEntry(
            **spec.model_dump(),
            status=existing.status if existing else "available",
            loaded_device=existing.loaded_device if existing else None,
            loaded_at=existing.loaded_at if existing else None,
        )
        self._models[spec.id] = entry
        return entry

    def get(self, model_id: str) -> Optional[ModelRegistryEntry]:
        """Retrieve a model entry by ID."""
        return self._models.get(model_id)

    def list_models(
        self,
        task: Optional[ModelTask] = None,
        backend: Optional[BackendType] = None,
    ) -> List[ModelRegistryEntry]:
        """List registered models with optional task and backend filters."""
        results = list(self._models.values())
        if task is not None:
            results = [m for m in results if m.task == task]
        if backend is not None:
            results = [m for m in results if m.backend == backend]
        return results

    def load_model(self, model_id: str, device: Optional[str] = None) -> LoadModelResponse:
        """Mark a registered model as loaded on the target or recommended device."""
        entry = self._models.get(model_id)
        if entry is None:
            raise KeyError(f"Model '{model_id}' is not registered.")

        runtime = probe_runtime_details()
        target_device = device or runtime.recommended_backend
        entry.status = "loaded"
        entry.loaded_device = target_device
        entry.loaded_at = datetime.now(timezone.utc).isoformat()
        return LoadModelResponse(
            model_id=model_id,
            status=entry.status,
            device=target_device,
            message=f"Model '{model_id}' marked loaded on '{target_device}'.",
        )

    def unload_model(self, model_id: str) -> LoadModelResponse:
        """Mark a registered model as unloaded and release its device assignment."""
        entry = self._models.get(model_id)
        if entry is None:
            raise KeyError(f"Model '{model_id}' is not registered.")

        entry.status = "unloaded"
        entry.loaded_device = None
        entry.loaded_at = None
        return LoadModelResponse(
            model_id=model_id,
            status=entry.status,
            device=None,
            message=f"Model '{model_id}' unloaded.",
        )

    def loaded_model_ids(self) -> List[str]:
        """Return IDs of all currently loaded models."""
        return [m.id for m in self._models.values() if m.status == "loaded"]

    def count(self) -> int:
        return len(self._models)


default_registry = ModelRegistry()
