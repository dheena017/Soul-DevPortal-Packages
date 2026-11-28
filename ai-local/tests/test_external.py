"""Isolated public facade and FastAPI router tests for ai-local."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import (
    CapabilityReport,
    RuntimeProbeResult,
    get_capabilities,
    probe_runtime_details,
    router,
)


def test_facade_exports() -> None:
    report = get_capabilities()
    assert isinstance(report, CapabilityReport)
    runtime = probe_runtime_details()
    assert isinstance(runtime, RuntimeProbeResult)
    assert router.prefix == "/api/ai-local"


def test_fastapi_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    health = client.get("/api/ai-local/health")
    assert health.status_code == 200
    assert health.json()["package"] == "ai-local"

    runtime = client.get("/api/ai-local/runtime")
    assert runtime.status_code == 200
    assert "recommended_backend" in runtime.json()

    models = client.get("/api/ai-local/models?task=embeddings")
    assert models.status_code == 200
    assert len(models.json()) >= 1

    reg = client.post(
        "/api/ai-local/models/register",
        json={
            "id": "custom-embedder",
            "name": "Custom Embedder",
            "task": "embeddings",
            "backend": "cpu",
            "size_mb": 42,
        },
    )
    assert reg.status_code == 200
    assert reg.json()["id"] == "custom-embedder"

    load = client.post("/api/ai-local/models/custom-embedder/load", json={"device": "cpu"})
    assert load.status_code == 200
    assert load.json()["status"] == "loaded"

    infer = client.post(
        "/api/ai-local/infer",
        json={
            "model_id": "custom-embedder",
            "inputs": ["test sentence"],
            "dry_run": True,
        },
    )
    assert infer.status_code == 200
    assert infer.json()["output"]["dimensions"] == 16

    stats = client.get("/api/ai-local/stats")
    assert stats.status_code == 200
    assert stats.json()["total_requests"] >= 1

    unload = client.post("/api/ai-local/models/custom-embedder/unload")
    assert unload.status_code == 200
    assert unload.json()["status"] == "unloaded"

    catalog = client.get("/api/ai-local/catalog?backend=webgpu")
    assert catalog.status_code == 200
    assert len(catalog.json()) >= 1

    vram = client.post(
        "/api/ai-local/vram-fit",
        json={"model_id": "qwen2.5-3b-instruct", "available_vram_mb": 8192},
    )
    assert vram.status_code == 200
    assert vram.json()["fits"] is True


def test_preview_runner() -> None:
    """Verify Preview/run_ai_local.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_local.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_local", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_exports()
    test_fastapi_routes()
    print("OK external: ai-local")
