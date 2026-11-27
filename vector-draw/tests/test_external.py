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


if __name__ == "__main__":
    test_routes_and_exports()
    print("OK external: vector-draw")
