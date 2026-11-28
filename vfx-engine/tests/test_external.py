"""Isolated public facade tests for vfx-engine."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import ChromakeyConfig, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/vfx-engine"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    res = client.post("/api/vfx-engine/chromakey", json=ChromakeyConfig().model_dump())
    assert res.status_code == 200
    assert res.json()["hex_color"] == "0x00FF00"

    mask_res = client.post(
        "/api/vfx-engine/validate-mask",
        json={"points": [[0.1, 0.1], [0.9, 0.1], [0.5, 0.9]]},
    )
    assert mask_res.status_code == 200
    assert mask_res.json()["valid"] is True


def test_preview_runner() -> None:
    """Verify Preview/run_vfx_engine.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_vfx_engine.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_vfx_engine", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: vfx-engine")
