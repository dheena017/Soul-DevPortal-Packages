"""Isolated public facade tests for npc-ai."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import BTNode, BTTickRequest, Blackboard, router, tick_behavior_tree


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/npc-ai/health").status_code == 200

    req = BTTickRequest(
        root=BTNode(id="act", kind="action", set_key="alert", set_value=True),
        blackboard=Blackboard(values={"alert": False}),
    )
    assert tick_behavior_tree(req).blackboard.values["alert"] is True

    resp = client.post("/api/npc-ai/tick", json=req.model_dump())
    assert resp.status_code == 200
    assert resp.json()["blackboard"]["values"]["alert"] is True


def test_preview_runner() -> None:
    """Verify Preview/run_npc_ai.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_npc_ai.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_npc_ai", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: npc-ai")
