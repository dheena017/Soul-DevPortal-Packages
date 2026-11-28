"""Isolated public facade and FastAPI route tests for ai-router."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import (
    RouteHealthTracker,
    check_provider_keys,
    get_capabilities,
    plan_route,
    resolve_route,
    router,
)


def test_fastapi_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/ai-router/health").status_code == 200
    assert "configured_keys" in client.get("/api/ai-router/providers/status").json()

    route_res = client.post(
        "/api/ai-router/route",
        json={"modality": "3d", "strategy": "local_first"},
    )
    assert route_res.status_code == 200
    assert route_res.json()["primary"]["target"] == "local"

    out_res = client.post(
        "/api/ai-router/outcome",
        json={"provider": "litellm", "success": True, "latency_ms": 120.0},
    )
    assert out_res.status_code == 200
    assert out_res.json()["total_calls"] == 1
    assert len(client.get("/api/ai-router/metrics").json()) >= 1


def test_preview_runner() -> None:
    """Verify Preview/run_ai_router.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ai_router.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ai_router", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    assert callable(get_capabilities)
    assert callable(resolve_route)
    assert callable(plan_route)
    assert callable(check_provider_keys)
    assert RouteHealthTracker is not None
    test_fastapi_routes()
    print("OK external: ai-router")
