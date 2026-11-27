"""Isolated public facade tests for render-queue."""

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

    enq = client.post("/api/render-queue/jobs", json={"project_id": "demo", "priority": 8})
    assert enq.status_code == 201
    jid = enq.json()["job_id"]

    claim = client.post("/api/render-queue/jobs/claim")
    assert claim.status_code == 200
    assert claim.json()["job_id"] == jid

    comp = client.post(f"/api/render-queue/jobs/{jid}/complete", json={"output_uri": "out.mp4"})
    assert comp.status_code == 200
    assert comp.json()["status"] == "completed"


if __name__ == "__main__":
    test_routes()
    print("OK external: render-queue")
