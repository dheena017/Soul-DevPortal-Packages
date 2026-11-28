"""Isolated public facade tests for stock-media."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import StockSearchRequest, router


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/stock-media"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    resp = client.post(
        "/api/stock-media/search",
        json=StockSearchRequest(query="workspace").model_dump(),
    )
    assert resp.status_code == 200
    assert resp.json()["total"] == 1

    attr_resp = client.post("/api/stock-media/attribution", json=["pexels-101"])
    assert attr_resp.status_code == 200
    assert "Pexels" in attr_resp.json()["markdown_credits"]


def test_preview_runner() -> None:
    """Verify Preview/run_stock_media.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_stock_media.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_stock_media", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: stock-media")
