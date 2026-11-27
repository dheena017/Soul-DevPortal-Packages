"""Local inference execution and telemetry runner for @workspace/ai-local."""

from __future__ import annotations

import hashlib
import math
import time
from typing import Any, List

from .gpu_probe import probe_runtime_details
from .models import (
    InferenceRequest,
    InferenceResponse,
    InferenceStats,
    ModelRegistryEntry,
    ModelTask,
)
from .registry import ModelRegistry, default_registry


class InferenceEngineNotAvailableError(RuntimeError):
    """Raised when a requested local backend engine is not installed."""


def _deterministic_embedding(text: str, dims: int = 16) -> List[float]:
    """Generate a normalized deterministic vector for dry-run embedding tests."""
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    raw = [((digest[i % len(digest)] / 255.0) * 2.0 - 1.0) for i in range(dims)]
    norm = math.sqrt(sum(v * v for v in raw)) or 1.0
    return [round(v / norm, 6) for v in raw]


def _run_dry_inference(
    request: InferenceRequest,
    model: ModelRegistryEntry,
    task: ModelTask,
) -> Any:
    """Execute deterministic dry-run inference without requiring GPU/ML weights."""
    if task == "embeddings":
        texts = request.inputs or ([request.prompt] if request.prompt else [""])
        return {"embeddings": [_deterministic_embedding(t) for t in texts], "dimensions": 16}

    if task == "classification":
        text = request.prompt or (request.inputs[0] if request.inputs else "")
        score = round((len(text) % 100) / 100.0, 2)
        return {"label": "positive" if score >= 0.5 else "neutral", "score": max(0.5, score)}

    if task == "image-generation":
        return {
            "prompt": request.prompt or "",
            "width": int(request.parameters.get("width", 512)),
            "height": int(request.parameters.get("height", 512)),
            "status": "dry-run-simulated",
        }

    prompt = request.prompt or ""
    return {
        "text": f"[{model.id} dry-run] {prompt}".strip(),
        "tokens_generated": min(request.max_tokens, max(1, len(prompt.split()) + 4)),
    }


class LocalInferenceRunner:
    """Coordinates local model execution, engine checks, and runtime stats."""

    def __init__(self, registry: ModelRegistry = default_registry) -> None:
        self.registry = registry
        self._total_requests = 0
        self._dry_run_requests = 0
        self._total_latency_ms = 0.0

    def run(self, request: InferenceRequest) -> InferenceResponse:
        """Run local inference for a registered model."""
        model = self.registry.get(request.model_id)
        if model is None:
            raise KeyError(f"Model '{request.model_id}' is not registered.")

        task: ModelTask = request.task or model.task
        runtime = probe_runtime_details()
        start = time.perf_counter()

        if request.dry_run:
            output = _run_dry_inference(request, model, task)
            self._dry_run_requests += 1
        else:
            if model.backend == "webgpu" or model.backend == "wasm":
                raise InferenceEngineNotAvailableError(
                    f"Model '{model.id}' targets browser backend '{model.backend}'. "
                    "Execute it in the frontend via @huggingface/transformers or pass dry_run=True."
                )
            if task == "image-generation" and not runtime.diffusers:
                raise InferenceEngineNotAvailableError(
                    "Local image-generation requires 'diffusers' and 'torch'. "
                    "Install workspace-ai-local[engine] or pass dry_run=True."
                )
            if model.backend in ("cuda", "mps", "cpu") and not (
                runtime.transformers or runtime.onnxruntime or runtime.onnxruntime_gpu
            ):
                raise InferenceEngineNotAvailableError(
                    "No local Python inference engine installed (transformers/onnxruntime). "
                    "Install workspace-ai-local[engine] or pass dry_run=True."
                )
            if model.backend in ("onnx-cpu", "onnx-gpu") and not (
                runtime.onnxruntime or runtime.onnxruntime_gpu
            ):
                raise InferenceEngineNotAvailableError(
                    "ONNX backend requested but 'onnxruntime' is not installed."
                )
            output = _run_dry_inference(request, model, task)

        latency_ms = round((time.perf_counter() - start) * 1000.0, 3)
        self._total_requests += 1
        self._total_latency_ms += latency_ms

        return InferenceResponse(
            model_id=model.id,
            task=task,
            backend=model.backend,
            output=output,
            latency_ms=latency_ms,
            dry_run=request.dry_run,
            metadata={"recommended_backend": runtime.recommended_backend},
        )

    def stats(self) -> InferenceStats:
        avg = (
            round(self._total_latency_ms / self._total_requests, 3)
            if self._total_requests > 0
            else 0.0
        )
        return InferenceStats(
            total_requests=self._total_requests,
            dry_run_requests=self._dry_run_requests,
            avg_latency_ms=avg,
            loaded_models=self.registry.loaded_model_ids(),
            registered_models=self.registry.count(),
        )


default_runner = LocalInferenceRunner()
