"""Core DRM license issuer, verifier, and forensic watermark engine for media-drm."""

import base64
import hashlib
import hmac
import json
import time
import uuid
from .models import (
    DrmHealthStatus,
    LicenseIssueRequest,
    LicenseVerifyResult,
    SignedLicense,
    WatermarkPayload,
    WatermarkResponse,
)

_DEFAULT_DRM_KEY = "devportal-media-drm-master-key"


def _sign_license_fields(
    license_id: str,
    asset_id: str,
    user_id: str,
    device_id: str,
    issued_at: int,
    expires_at: int,
    key_id: str,
    secret: str,
) -> str:
    canonical = f"{license_id}:{asset_id}:{user_id}:{device_id}:{issued_at}:{expires_at}:{key_id}"
    return hmac.new(secret.encode("utf-8"), canonical.encode("utf-8"), hashlib.sha256).hexdigest()


def issue_drm_license(
    req: LicenseIssueRequest,
    secret: str = _DEFAULT_DRM_KEY,
    now_ts: int | None = None,
) -> SignedLicense:
    """Issue a signed DRM playback license after enforcing HDCP policy."""
    if req.policy.hdcp_required and req.hdcp_level < req.policy.min_hdcp_level:
        raise ValueError(
            f"Device HDCP level {req.hdcp_level} below required {req.policy.min_hdcp_level}"
        )
    if req.policy.ttl_seconds <= 0:
        raise ValueError("ttl_seconds must be positive")

    issued_at = int(time.time()) if now_ts is None else now_ts
    expires_at = issued_at + req.policy.ttl_seconds
    license_id = f"lic_{uuid.uuid4().hex[:16]}"
    key_id = hashlib.sha256(f"{req.policy.tenant_id}:{req.policy.asset_id}".encode()).hexdigest()[:16]
    sig = _sign_license_fields(
        license_id,
        req.policy.asset_id,
        req.user_id,
        req.device_id,
        issued_at,
        expires_at,
        key_id,
        secret,
    )
    return SignedLicense(
        license_id=license_id,
        asset_id=req.policy.asset_id,
        user_id=req.user_id,
        device_id=req.device_id,
        issued_at=issued_at,
        expires_at=expires_at,
        key_id=key_id,
        signature=sig,
        policy=req.policy,
    )


def verify_drm_license(
    lic: SignedLicense,
    secret: str = _DEFAULT_DRM_KEY,
    now_ts: int | None = None,
) -> LicenseVerifyResult:
    """Verify HMAC-SHA256 license signature and expiration."""
    expected = _sign_license_fields(
        lic.license_id,
        lic.asset_id,
        lic.user_id,
        lic.device_id,
        lic.issued_at,
        lic.expires_at,
        lic.key_id,
        secret,
    )
    if not hmac.compare_digest(lic.signature, expected):
        return LicenseVerifyResult(valid=False, reason="Invalid license signature", remaining_seconds=0)

    current = int(time.time()) if now_ts is None else now_ts
    if current >= lic.expires_at:
        return LicenseVerifyResult(valid=False, reason="License expired", remaining_seconds=0)
    return LicenseVerifyResult(
        valid=True,
        reason="License valid",
        remaining_seconds=lic.expires_at - current,
    )


def encode_watermark(payload: WatermarkPayload, secret: str = _DEFAULT_DRM_KEY) -> WatermarkResponse:
    """Encode a compact signed forensic session watermark tag."""
    raw = payload.model_dump_json().encode("utf-8")
    b64 = base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")
    mac = hmac.new(secret.encode("utf-8"), b64.encode("ascii"), hashlib.sha256).hexdigest()[:16]
    return WatermarkResponse(encoded_tag=f"wm1.{b64}.{mac}", payload=payload)


def decode_watermark(encoded_tag: str, secret: str = _DEFAULT_DRM_KEY) -> WatermarkPayload:
    """Verify and decode a forensic watermark tag."""
    parts = encoded_tag.split(".")
    if len(parts) != 3 or parts[0] != "wm1":
        raise ValueError("Invalid watermark format")
    _, b64, mac = parts
    expected_mac = hmac.new(secret.encode("utf-8"), b64.encode("ascii"), hashlib.sha256).hexdigest()[:16]
    if not hmac.compare_digest(mac, expected_mac):
        raise ValueError("Watermark signature mismatch")
    padded = b64 + "=" * (-len(b64) % 4)
    data = json.loads(base64.urlsafe_b64decode(padded).decode("utf-8"))
    return WatermarkPayload(**data)


def get_health() -> DrmHealthStatus:
    """Return service health metadata for media-drm."""
    return DrmHealthStatus()
