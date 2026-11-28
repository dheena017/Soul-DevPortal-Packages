"""Isolated public facade tests for bg-remover."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import MattingConfig, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/bg-remover"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    res = client.post(
        "/api/bg-remover/plan-matting",
        json={"config": MattingConfig().model_dump(), "width": 1280, "height": 720},
    )
    assert res.status_code == 200
    assert res.json()["valid"] is True

    mask = client.post(
        "/api/bg-remover/analyze-mask",
        json={"mask_rows": [[0, 255], [0, 0]], "threshold": 128},
    )
    assert mask.status_code == 200
    assert mask.json()["foreground_pixels"] == 1
    assert mask.json()["bounding_box"] == [1, 0, 1, 1]


def test_preview_runner() -> None:
    """Verify Preview/run_bg_remover.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_bg_remover.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_bg_remover", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: bg-remover")
