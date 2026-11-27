"""Isolated public facade tests for stem-splitter."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import MixdownPlan, StemMixChannel, StemName, compile_stem_mixdown, router


def test_facade_and_routes() -> None:
    mix = compile_stem_mixdown([StemMixChannel(stem=StemName.VOCALS, gain_db=0.0)])
    assert isinstance(mix, MixdownPlan)

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_models = client.get("/api/stem-splitter/models")
    assert r_models.status_code == 200
    assert "htdemucs_6s" in r_models.json()

    r_sep = client.post(
        "/api/stem-splitter/separate/plan",
        json={"input_path": "demo.mp3", "duration_sec": 60.0, "model": "htdemucs_6s"},
    )
    assert r_sep.status_code == 200
    assert r_sep.json()["estimated_vram_mb"] == 4200


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: stem-splitter")
