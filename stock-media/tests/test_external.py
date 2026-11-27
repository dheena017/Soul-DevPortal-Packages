"""Isolated public facade tests for stock-media."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import StockSearchRequest, router


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/stock-media"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    resp = client.post(
        "/api/stock-media/search",
        json=StockSearchRequest(query="workspace").model_dump(),
    )
    assert resp.status_code == 200
    assert resp.json()["total"] == 1

    attr_resp = client.post("/api/stock-media/attribution", json=["pexels-101"])
    assert attr_resp.status_code == 200
    assert "Pexels" in attr_resp.json()["markdown_credits"]


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: stock-media")
