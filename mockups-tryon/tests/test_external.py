"""Isolated public facade tests for mockups-tryon."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import MockupPlacementRequest, router


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/mockups-tryon"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    surf_resp = client.get("/api/mockups-tryon/surfaces")
    assert surf_resp.status_code == 200
    assert len(surf_resp.json()) == 4

    place_resp = client.post(
        "/api/mockups-tryon/place-artwork",
        json=MockupPlacementRequest(surface_id="mug-wrap", artwork_width=2400, artwork_height=950).model_dump(),
    )
    assert place_resp.status_code == 200
    assert place_resp.json()["dpi_ok"] is True


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: mockups-tryon")
