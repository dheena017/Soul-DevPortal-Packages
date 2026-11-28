"""Isolated public facade tests for code-video."""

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

    res = client.post(
        "/api/code-video/diff",
        json={"before_code": "a = 1", "after_code": "a = 2", "language": "python"},
    )
    assert res.status_code == 200
    assert res.json()["added_lines"] == 1

    tl_res = client.post(
        "/api/code-video/timeline",
        json={"slides": [{"title": "Intro", "code": "print('ok')", "hold_sec": 1.0}]},
    )
    assert tl_res.status_code == 200
    assert tl_res.json()["steps"][0]["typed_chars"] == 11


def test_preview_runner() -> None:
    """Verify Preview/run_code_video.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_code_video.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_code_video", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: code-video")
