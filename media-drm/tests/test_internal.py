"""Isolated internal unit tests for media-drm."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    decode_watermark,
    encode_watermark,
    issue_drm_license,
    verify_drm_license,
)
from internal.models import LicenseIssueRequest, LicensePolicy, WatermarkPayload


def test_license_issue_and_verify() -> None:
    policy = LicensePolicy(asset_id="movie-4k", ttl_seconds=600, hdcp_required=True, min_hdcp_level=2)
    lic = issue_drm_license(
        LicenseIssueRequest(user_id="u1", device_id="dev-tv", hdcp_level=2, policy=policy),
        now_ts=1000,
    )
    ok = verify_drm_license(lic, now_ts=1200)
    assert ok.valid is True
    assert ok.remaining_seconds == 400

    expired = verify_drm_license(lic, now_ts=1600)
    assert expired.valid is False
    assert expired.reason == "License expired"

    try:
        issue_drm_license(
            LicenseIssueRequest(user_id="u1", device_id="dev-old", hdcp_level=0, policy=policy)
        )
        raise AssertionError("Expected HDCP rejection")
    except ValueError as exc:
        assert "HDCP" in str(exc)


def test_watermark_roundtrip() -> None:
    wm = encode_watermark(WatermarkPayload(user_id="u1", session_id="sess-99", timestamp=12345))
    decoded = decode_watermark(wm.encoded_tag)
    assert decoded.user_id == "u1"
    assert decoded.session_id == "sess-99"


if __name__ == "__main__":
    test_license_issue_and_verify()
    test_watermark_roundtrip()
    print("OK internal: media-drm")
