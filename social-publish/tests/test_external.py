"""Isolated public facade tests for social-publish."""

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

    plats = client.get("/api/social-publish/platforms")
    assert plats.status_code == 200
    assert len(plats.json()) == 5

    plan = client.post(
        "/api/social-publish/plan",
        json={
            "caption": "Too long for shorts",
            "asset": {"width": 1080, "height": 1920, "duration_sec": 75.0},
            "platforms": ["youtube_shorts"],
        },
    )
    assert plan.status_code == 200
    assert plan.json()["all_ready"] is False


def test_preview_runner() -> None:
    """Verify Preview/run_social_publish.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_social_publish.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_social_publish", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: social-publish")
