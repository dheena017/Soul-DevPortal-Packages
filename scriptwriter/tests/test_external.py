"""Isolated public facade tests for scriptwriter."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import router


def test_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    script = "EXT. ROOFTOP - DAWN\n\nKAI looks out.\n\nKAI\nTime to ship.\n"
    res = client.post("/api/scriptwriter/parse", json={"fountain_text": script, "title": "Launch"})
    assert res.status_code == 200
    assert res.json()["scene_count"] == 1
    assert res.json()["character_names"] == ["KAI"]

    shot_res = client.post("/api/scriptwriter/shot-list", json={"fountain_text": script})
    assert shot_res.status_code == 200
    assert shot_res.json()[0]["location"] == "ROOFTOP"


def test_preview_runner() -> None:
    """Verify Preview/run_scriptwriter.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_scriptwriter.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_scriptwriter", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: scriptwriter")
