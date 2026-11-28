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


def test_preview_runner() -> None:
    """Verify Preview/run_watermark_qr.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_watermark_qr.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_watermark_qr", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: watermark-qr")
