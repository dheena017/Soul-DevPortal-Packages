"""Isolated public facade tests for ui-prototype."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import (
    ComponentNode,
    PrototypeFlow,
    PrototypeScreen,
    router,
    validate_prototype_flow,
)


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/ui-prototype/health").status_code == 200

    flow = PrototypeFlow(
        id="f1",
        name="Onboarding",
        entry_screen_id="s1",
        screens=[
            PrototypeScreen(
                id="s1",
                name="Welcome",
                route="/welcome",
                root=ComponentNode(id="n1", component_type="Card"),
            )
        ],
    )
    assert validate_prototype_flow(flow).valid is True
    resp = client.post("/api/ui-prototype/validate", json=flow.model_dump())
    assert resp.status_code == 200
    assert resp.json()["valid"] is True


def test_preview_runner() -> None:
    """Verify Preview/run_ui_prototype.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ui_prototype.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ui_prototype", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ui-prototype")
