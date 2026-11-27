"""Isolated public facade tests for ui-export."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import ExportRequest, UINode, generate_ui_code, router


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/ui-export/health").status_code == 200

    req = ExportRequest(
        component_name="ActionBar",
        target="react-tsx",
        root=UINode(tag="button", text="Save"),
    )
    assert "export function ActionBar" in generate_ui_code(req).code

    resp = client.post("/api/ui-export/generate", json=req.model_dump())
    assert resp.status_code == 200
    assert resp.json()["file_extension"] == ".tsx"


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: ui-export")
