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


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: ui-prototype")
