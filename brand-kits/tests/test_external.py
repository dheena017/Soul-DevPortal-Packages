"""Isolated public facade tests for brand-kits."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import BrandColor, BrandKitCreate, router


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/brand-kits"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    create_resp = client.post(
        "/api/brand-kits",
        json=BrandKitCreate(
            name="Nova",
            slug="nova-brand",
            colors=[BrandColor(name="brand", hex="#10B981")],
        ).model_dump(),
    )
    assert create_resp.status_code == 201
    kit_id = create_resp.json()["id"]

    css_resp = client.get(f"/api/brand-kits/{kit_id}/tailwind-theme")
    assert css_resp.status_code == 200
    assert "--color-brand: #10b981;" in css_resp.json()["css"]

    del_resp = client.delete(f"/api/brand-kits/{kit_id}")
    assert del_resp.status_code == 200


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: brand-kits")
