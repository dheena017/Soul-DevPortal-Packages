"""Isolated public facade tests for motion-2d."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import AnimatedProperty, Keyframe, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/motion-2d"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    prop = AnimatedProperty(
        name="opacity",
        keyframes=[Keyframe(time_sec=0.0, value=0.0), Keyframe(time_sec=1.0, value=1.0)],
    ).model_dump()
    res = client.post("/api/motion-2d/evaluate", json={"property": prop, "time_sec": 0.5})
    assert res.status_code == 200
    assert res.json()["value"] == 0.5

    lottie = client.post(
        "/api/motion-2d/validate-lottie",
        json={"payload": {"v": "5.9", "fr": 60, "ip": 0, "op": 120, "w": 1920, "h": 1080, "layers": []}},
    )
    assert lottie.status_code == 200
    assert lottie.json()["valid"] is True
    assert lottie.json()["duration_sec"] == 2.0


def test_preview_runner() -> None:
    """Verify Preview/run_motion_2d.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_motion_2d.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_motion_2d", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: motion-2d")
