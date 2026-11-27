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


if __name__ == "__main__":
    test_routes()
    print("OK external: branch-video")
