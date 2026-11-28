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


def test_preview_runner() -> None:
    """Verify Preview/run_ui_export.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ui_export.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ui_export", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ui-export")
