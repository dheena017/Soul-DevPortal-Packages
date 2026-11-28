"""Isolated public facade tests for version-history."""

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

    bump = client.post("/api/version-history/semver/bump", json={"version": "2.0.5", "part": "major"})
    assert bump.status_code == 200
    assert bump.json()["next_version"] == "3.0.0"

    snap = client.post(
        "/api/version-history/snapshots",
        json={"project_id": "p1", "author": "a", "message": "m", "payload": {"k": 1}},
    )
    assert snap.status_code == 201
    assert len(client.get("/api/version-history/snapshots/p1").json()) == 1


def test_preview_runner() -> None:
    """Verify Preview/run_version_history.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_version_history.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_version_history", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes()
    print("OK external: version-history")
