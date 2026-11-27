"""Isolated public facade tests for watermark-qr."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import QRPayloadType, QRSpecRequest, WatermarkRequest, router


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/watermark-qr"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    wm_resp = client.post(
        "/api/watermark-qr/watermark-filter",
        json=WatermarkRequest(canvas_width=1280, canvas_height=720, overlay_width=200, overlay_height=200).model_dump(),
    )
    assert wm_resp.status_code == 200
    assert "overlay=" in wm_resp.json()["ffmpeg_overlay_filter"]

    qr_resp = client.post(
        "/api/watermark-qr/qr-spec",
        json=QRSpecRequest(payload_type=QRPayloadType.URL, content="https://example.com").model_dump(),
    )
    assert qr_resp.status_code == 200
    assert qr_resp.json()["encoded_payload"] == "https://example.com"


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: watermark-qr")
