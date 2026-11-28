"""Isolated public facade tests for render-3d."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import RenderJobSpec, RenderPresetRequest, build_render_job, router


def test_facade_and_routes() -> None:
    job = build_render_job(RenderPresetRequest(blend_file="scene.blend"))
    assert isinstance(job, RenderJobSpec)

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_presets = client.get("/api/render-3d/presets")
    assert r_presets.status_code == 200
    assert "eevee_preview" in r_presets.json()

    r_plan = client.post("/api/render-3d/render/plan", json={"blend_file": "shot.blend", "samples": 64})
    assert r_plan.status_code == 200
    assert r_plan.json()["bpy_overrides"]["cycles.samples"] == 64


def test_preview_runner() -> None:
    """Verify Preview/run_render_3d.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_render_3d.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_render_3d", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: render-3d")
