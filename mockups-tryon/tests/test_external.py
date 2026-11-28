"""Isolated public facade tests for mockups-tryon."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import MockupPlacementRequest, router


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/mockups-tryon"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    surf_resp = client.get("/api/mockups-tryon/surfaces")
    assert surf_resp.status_code == 200
    assert len(surf_resp.json()) == 4

    place_resp = client.post(
        "/api/mockups-tryon/place-artwork",
        json=MockupPlacementRequest(surface_id="mug-wrap", artwork_width=2400, artwork_height=950).model_dump(),
    )
    assert place_resp.status_code == 200
    assert place_resp.json()["dpi_ok"] is True


def test_preview_runner() -> None:
    """Verify Preview/run_mockups_tryon.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_mockups_tryon.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_mockups_tryon", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: mockups-tryon")
