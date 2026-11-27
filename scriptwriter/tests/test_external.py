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


if __name__ == "__main__":
    test_routes()
    print("OK external: scriptwriter")
