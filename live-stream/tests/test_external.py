"""Isolated public facade tests for live-stream."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import HLSLadderPlan, HLSLadderRequest, build_abr_hls_ladder, router


def test_facade_and_routes() -> None:
    plan = build_abr_hls_ladder(HLSLadderRequest())
    assert isinstance(plan, HLSLadderPlan)

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_grant = client.post(
        "/api/live-stream/room/grant",
        json={"room_name": "main", "participant_identity": "host1", "role": "host"},
    )
    assert r_grant.status_code == 200
    assert r_grant.json()["video"]["roomAdmin"] is True

    r_hls = client.post("/api/live-stream/hls/ladder", json={"segment_duration_sec": 6})
    assert r_hls.status_code == 200
    assert len(r_hls.json()["variants"]) == 3


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: live-stream")
