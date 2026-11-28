"""Isolated public facade tests for vector-draw."""

import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import RectPrimitive, SVGDocumentSpec, router


def test_routes_and_exports() -> None:
    assert router.prefix == "/api/vector-draw"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    svg_res = client.post(
        "/api/vector-draw/build-svg",
        json=SVGDocumentSpec(primitives=[RectPrimitive(width=100, height=50)]).model_dump(),
    )
    assert svg_res.status_code == 200
    assert "<rect " in svg_res.text

    san = client.post(
        "/api/vector-draw/sanitize-svg",
        json={"svg_content": '<svg xmlns="http://www.w3.org/2000/svg"><script>x()</script><circle cx="5" cy="5" r="4"/></svg>'},
    )
    assert san.status_code == 200
    assert san.json()["removed_elements"] == 1


def test_preview_runner() -> None:
    """Verify Preview/run_vector_draw.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_vector_draw.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_vector_draw", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_routes_and_exports()
    print("OK external: vector-draw")
