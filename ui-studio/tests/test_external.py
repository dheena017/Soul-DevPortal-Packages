"""Isolated public facade tests for ui-studio."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import CanvasElement, detect_overlaps, router


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/ui-studio/health").status_code == 200

    els = [
        CanvasElement(id="e1", x=0, y=0, width=40, height=40),
        CanvasElement(id="e2", x=20, y=20, width=40, height=40),
    ]
    assert len(detect_overlaps(els).overlapping_pairs) == 1

    resp = client.post(
        "/api/ui-studio/snap",
        json={"elements": [e.model_dump() for e in els], "grid_size": 16},
    )
    assert resp.status_code == 200
    assert resp.json()[1]["x"] == 16.0


def test_preview_runner() -> None:
    """Verify Preview/run_ui_studio.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ui_studio.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ui_studio", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ui-studio")
