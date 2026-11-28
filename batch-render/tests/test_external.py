"""Isolated public facade tests for batch-render."""

import os
import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import BatchRenderItem, BatchRenderJobRequest, router


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/batch-render"
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["BATCH_RENDER_DB_PATH"] = str(Path(tmp) / "batch_ext.db")
        import internal.engine as eng
        eng._default_store = None

        app = FastAPI()
        app.include_router(router)
        client = TestClient(app)

        assert client.get("/api/batch-render/health").status_code == 200

        presets_resp = client.get("/api/batch-render/presets")
        assert presets_resp.status_code == 200
        assert len(presets_resp.json()) >= 5

        plan_resp = client.post(
            "/api/batch-render/plan",
            json=BatchRenderJobRequest(
                job_name="test-job",
                items=[BatchRenderItem(id="clip1", source_path="clip1.mp4", presets=["720p-web"])],
            ).model_dump(),
        )
        assert plan_resp.status_code == 200
        assert plan_resp.json()["total_tasks"] == 1

        csv_resp = client.post(
            "/api/batch-render/jobs/from-csv",
            json={
                "job_name": "csv-campaign",
                "csv_text": "id,source_path,presets,cta\nv1,in/v1.mp4,720p-web,Buy\n",
                "composition_id": "Promo",
            },
        )
        assert csv_resp.status_code == 200
        job_id = csv_resp.json()["job_id"]
        task_id = csv_resp.json()["tasks"][0]["task_id"]

        upd = client.patch(
            f"/api/batch-render/jobs/{job_id}/tasks/{task_id}",
            json={"status": "completed"},
        )
        assert upd.status_code == 200
        assert upd.json()["status"] == "completed"
        assert upd.json()["progress_pct"] == 100.0

        jobs_resp = client.get("/api/batch-render/jobs")
        assert jobs_resp.status_code == 200
        assert len(jobs_resp.json()) == 1

        eng._default_store = None


def test_preview_runner() -> None:
    """Verify Preview/run_batch_render.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_batch_render.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_batch_render", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: batch-render")
