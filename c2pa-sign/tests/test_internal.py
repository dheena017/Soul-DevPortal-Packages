"""Isolated internal unit tests for c2pa-sign."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_c2pa_manifest, verify_c2pa_manifest
from internal.models import C2PAClaimRequest


def test_build_and_verify_manifest() -> None:
    req = C2PAClaimRequest(
        title="Render Output",
        payload_utf8="binary-video-stream-bytes",
        actions=["c2pa.created", "c2pa.transcoded"],
        author="Soul Studio",
    )
    manifest = build_c2pa_manifest(req)
    assert manifest.claim_id.startswith("urn:uuid:")
    assert len(manifest.asset_sha256) == 64

    ok = verify_c2pa_manifest(manifest, payload_bytes=b"binary-video-stream-bytes")
    assert ok.valid is True
    assert ok.asset_digest_match is True

    tampered = verify_c2pa_manifest(manifest, payload_bytes=b"modified-bytes")
    assert tampered.valid is False
    assert tampered.asset_digest_match is False


if __name__ == "__main__":
    test_build_and_verify_manifest()
    print("OK internal: c2pa-sign")
