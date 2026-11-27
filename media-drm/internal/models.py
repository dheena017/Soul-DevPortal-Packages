"""Pydantic schemas for media-drm."""

from typing import Literal
from pydantic import BaseModel


class LicensePolicy(BaseModel):
    asset_id: str
    tenant_id: str = "default"
    ttl_seconds: int = 86400
    allow_offline: bool = False
    hdcp_required: bool = True
    min_hdcp_level: int = 1


class LicenseIssueRequest(BaseModel):
    user_id: str
    device_id: str
    hdcp_level: int = 2
    policy: LicensePolicy


class SignedLicense(BaseModel):
    license_id: str
    asset_id: str
    user_id: str
    device_id: str
    issued_at: int
    expires_at: int
    key_id: str
    signature: str
    policy: LicensePolicy


class LicenseVerifyResult(BaseModel):
    valid: bool
    reason: str
    remaining_seconds: int = 0


class WatermarkPayload(BaseModel):
    user_id: str
    session_id: str
    timestamp: int


class WatermarkResponse(BaseModel):
    encoded_tag: str
    payload: WatermarkPayload


class DrmHealthStatus(BaseModel):
    package: str = "media-drm"
    domain: str = "12. Security, Auth & Billing"
    status: Literal["ok"] = "ok"
    cipher_suite: str = "hmac-sha256-cenc"
