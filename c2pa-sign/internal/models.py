"""Pydantic schemas for c2pa-sign (C2PA Content Credentials manifest & SHA-256 verifier)."""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class C2PAAssertion(BaseModel):
    label: str
    data: Dict[str, Any] = Field(default_factory=dict)


class C2PAClaimRequest(BaseModel):
    title: str = Field(..., min_length=1)
    format: str = Field(default="video/mp4")
    claim_generator: str = Field(default="Soul-DevPortal/1.0")
    asset_sha256: Optional[str] = None
    payload_utf8: Optional[str] = None
    actions: List[str] = Field(default_factory=lambda: ["c2pa.created"])
    author: Optional[str] = None
    signing_secret: str = Field(default="local-dev-c2pa-secret")


class C2PAManifest(BaseModel):
    claim_id: str
    title: str
    format: str
    claim_generator: str
    asset_sha256: str
    assertions: List[C2PAAssertion]
    manifest_sha256: str
    signature_hmac_sha256: str
    signed_at: str


class VerifyDigestRequest(BaseModel):
    manifest: C2PAManifest
    payload_utf8: Optional[str] = None
    asset_sha256: Optional[str] = None
    signing_secret: str = Field(default="local-dev-c2pa-secret")


class VerifyDigestResult(BaseModel):
    valid: bool
    asset_digest_match: bool
    manifest_digest_match: bool
    signature_match: bool
    reason: Optional[str] = None
