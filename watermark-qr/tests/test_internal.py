"""Isolated internal unit tests for watermark-qr."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compute_qr_spec, compute_watermark_placement
from internal.models import (
    QRErrorCorrection,
    QRPayloadType,
    QRSpecRequest,
    WatermarkPosition,
    WatermarkRequest,
)


def test_watermark_placement() -> None:
    res = compute_watermark_placement(
        WatermarkRequest(
            canvas_width=1920,
            canvas_height=1080,
            overlay_width=400,
            overlay_height=100,
            position=WatermarkPosition.BOTTOM_RIGHT,
            margin_px=20,
            opacity=0.6,
            scale_pct=10.0,
        )
    )
    assert res.scaled_width == 192
    assert res.scaled_height == 48
    assert res.x == 1920 - 192 - 20
    assert res.y == 1080 - 48 - 20
    assert "colorchannelmixer=aa=0.60" in res.ffmpeg_overlay_filter


def test_qr_spec() -> None:
    qr = compute_qr_spec(
        QRSpecRequest(
            payload_type=QRPayloadType.WIFI,
            wifi_ssid="StudioGuest",
            wifi_password="secret",
            error_correction=QRErrorCorrection.Q,
            module_px=10,
            quiet_zone_modules=4,
        )
    )
    assert qr.encoded_payload == "WIFI:T:WPA;S:StudioGuest;P:secret;;"
    assert qr.matrix_modules >= 21
    assert qr.image_size_px == (qr.matrix_modules + 8) * 10


if __name__ == "__main__":
    test_watermark_placement()
    test_qr_spec()
    print("OK internal: watermark-qr")
