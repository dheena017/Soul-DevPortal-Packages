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


def test_preview_runner() -> None:
    """Verify Preview/run_render_queue.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_render_queue.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_render_queue", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: render-queue")
