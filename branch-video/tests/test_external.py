"""Isolated public facade tests for branch-video."""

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

    graph = {
        "graph_id": "g1",
        "start_node_id": "n1",
        "nodes": [
            {"node_id": "n1", "title": "Start", "video_uri": "1.mp4", "choices": [{"choice_id": "go", "label": "Go", "target_node_id": "n2"}]},
            {"node_id": "n2", "title": "End", "video_uri": "2.mp4", "is_terminal": True},
        ],
    }
    res = client.post("/api/branch-video/validate", json=graph)
    assert res.status_code == 200
    assert res.json()["valid"] is True

    adv = client.post(
        "/api/branch-video/advance",
        json={"graph": graph, "state": {"current_node_id": "n1"}, "choice_id": "go"},
    )
    assert adv.status_code == 200
    assert adv.json()["is_ended"] is True


def test_preview_runner() -> None:
    """Verify Preview/run_branch_video.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_branch_video.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_branch_video", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: branch-video")
