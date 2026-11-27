"""Isolated internal unit tests for ai-local."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    LocalInferenceRunner,
    ModelRegistry,
    build_capability_report,
    check_vram_fit,
    list_local_models,
    probe_engines,
)
from internal.gpu_probe import probe_local_runtime, probe_runtime_details, recommend_backend
from internal.models import InferenceRequest, ModelSpec
from internal.runner import InferenceEngineNotAvailableError


def test_probe_engines_returns_dict() -> None:
    engines = probe_engines()
    assert isinstance(engines, dict)
    assert "fastapi" in engines


def test_capability_report() -> None:
    report = build_capability_report()
    assert report.package == "ai-local"
    assert report.domain == "0. Core AI Orchestration"


def test_runtime_probe_and_recommendation() -> None:
    details = probe_runtime_details()
    assert details.cpu_count >= 1
    assert details.recommended_backend in ("cuda", "mps", "onnx-gpu", "onnx-cpu", "cpu")
    legacy = probe_local_runtime()
    assert isinstance(legacy, dict)
    assert "cuda_available" in legacy
    assert recommend_backend(True, False, [], False) == "cuda"
    assert recommend_backend(False, True, [], False) == "mps"
    assert recommend_backend(False, False, ["CUDAExecutionProvider"], True) == "onnx-gpu"
    assert recommend_backend(False, False, ["CPUExecutionProvider"], True) == "onnx-cpu"
    assert recommend_backend(False, False, [], False) == "cpu"


def test_model_registry_lifecycle() -> None:
    registry = ModelRegistry()
    all_models = registry.list_models()
    assert len(all_models) >= 5

    emb_models = registry.list_models(task="embeddings")
    assert all(m.task == "embeddings" for m in emb_models)

    custom = registry.register(
        ModelSpec(
            id="test-local-llm",
            name="Test Local LLM",
            task="text-generation",
            backend="cpu",
            size_mb=500,
        )
    )
    assert custom.status == "available"

    loaded = registry.load_model("test-local-llm", device="cpu")
    assert loaded.status == "loaded"
    assert "test-local-llm" in registry.loaded_model_ids()

    unloaded = registry.unload_model("test-local-llm")
    assert unloaded.status == "unloaded"
    assert "test-local-llm" not in registry.loaded_model_ids()


def test_local_inference_runner() -> None:
    registry = ModelRegistry()
    runner = LocalInferenceRunner(registry=registry)

    emb_res = runner.run(
        InferenceRequest(
            model_id="bge-small-en-v1.5",
            inputs=["hello world", "local ai"],
            dry_run=True,
        )
    )
    assert emb_res.dry_run is True
    assert len(emb_res.output["embeddings"]) == 2
    assert emb_res.output["dimensions"] == 16

    gen_res = runner.run(
        InferenceRequest(
            model_id="qwen2.5-3b-instruct",
            prompt="Explain WebGPU",
            dry_run=True,
        )
    )
    assert "dry-run" in gen_res.output["text"]

    # Browser-targeted model without dry_run should raise a clear error
    try:
        runner.run(InferenceRequest(model_id="all-minilm-l6-v2-webgpu", inputs=["hi"], dry_run=False))
        assert False, "Expected InferenceEngineNotAvailableError"
    except InferenceEngineNotAvailableError:
        pass

    stats = runner.stats()
    assert stats.total_requests == 2
    assert stats.dry_run_requests == 2


def test_catalog_and_vram_fit() -> None:
    catalog = list_local_models()
    assert len(catalog) >= 5
    webgpu_models = list_local_models(backend="webgpu")
    assert len(webgpu_models) >= 1

    fit_ok = check_vram_fit("qwen2.5-3b-instruct", available_vram_mb=8192)
    assert fit_ok.fits is True
    assert fit_ok.headroom_mb == 4096

    fit_low = check_vram_fit("sdxl-turbo-local", available_vram_mb=2048)
    assert fit_low.fits is False
    assert fit_low.recommended_backend in ("cpu", "onnx-cpu")


if __name__ == "__main__":
    test_probe_engines_returns_dict()
    test_capability_report()
    test_runtime_probe_and_recommendation()
    test_model_registry_lifecycle()
    test_local_inference_runner()
    test_catalog_and_vram_fit()
    print("OK internal: ai-local")
