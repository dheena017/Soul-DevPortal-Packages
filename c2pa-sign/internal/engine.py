"""Core internal engine for c2pa-sign (C2PA manifest claim builder & SHA-256 verifier)."""

import hashlib
import hmac
import json
import uuid
from datetime import datetime, timezone
from typing import List
from .models import (
    C2PAAssertion,
    C2PAClaimRequest,
    C2PAManifest,
    VerifyDigestResult,
)


def compute_sha256_bytes(data: bytes) -> str:
    """Compute lowercase hex SHA-256 digest of raw bytes."""
    return hashlib.sha256(data).hexdigest()


def _canonical_manifest_body(
    claim_id: str,
    title: str,
    fmt: str,
    claim_generator: str,
    asset_sha256: str,
    assertions: List[C2PAAssertion],
    signed_at: str,
) -> bytes:
    body = {
        "claim_id": claim_id,
        "title": title,
        "format": fmt,
        "claim_generator": claim_generator,
        "asset_sha256": asset_sha256,
        "assertions": [a.model_dump() for a in assertions],
        "signed_at": signed_at,
    }
    return json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")


def build_c2pa_manifest(req: C2PAClaimRequest) -> C2PAManifest:
    """Build a C2PA-structured manifest claim with SHA-256 asset digest and HMAC signature."""
    if req.asset_sha256:
        asset_hash = req.asset_sha256.lower().strip()
    elif req.payload_utf8 is not None:
        asset_hash = compute_sha256_bytes(req.payload_utf8.encode("utf-8"))
    else:
        raise ValueError("Either asset_sha256 or payload_utf8 must be provided")

    assertions: List[C2PAAssertion] = [
        C2PAAssertion(
            label="c2pa.actions",
            data={"actions": [{"action": act} for act in req.actions]},
        ),
        C2PAAssertion(
            label="c2pa.hash.data",
            data={"alg": "sha256", "hash": asset_hash},
        ),
    ]
    if req.author:
        assertions.append(
            C2PAAssertion(label="stds.schema-org.CreativeWork", data={"author": req.author})
        )

    claim_id = f"urn:uuid:{uuid.uuid4()}"
    signed_at = datetime.now(timezone.utc).isoformat()
    canonical = _canonical_manifest_body(
        claim_id, req.title, req.format, req.claim_generator, asset_hash, assertions, signed_at
    )
    manifest_hash = hashlib.sha256(canonical).hexdigest()
    sig = hmac.new(req.signing_secret.encode("utf-8"), canonical, hashlib.sha256).hexdigest()

    return C2PAManifest(
        claim_id=claim_id,
        title=req.title,
        format=req.format,
        claim_generator=req.claim_generator,
        asset_sha256=asset_hash,
        assertions=assertions,
        manifest_sha256=manifest_hash,
        signature_hmac_sha256=sig,
        signed_at=signed_at,
    )


def verify_c2pa_manifest(
    manifest: C2PAManifest,
    payload_bytes: bytes | None = None,
    asset_sha256: str | None = None,
    signing_secret: str = "local-dev-c2pa-secret",
) -> VerifyDigestResult:
    """Verify asset SHA-256 digest, manifest integrity hash, and HMAC signature."""
    if payload_bytes is not None:
        expected_asset = compute_sha256_bytes(payload_bytes)
    elif asset_sha256 is not None:
        expected_asset = asset_sha256.lower().strip()
    else:
        expected_asset = manifest.asset_sha256

    asset_ok = hmac.compare_digest(manifest.asset_sha256, expected_asset)

    canonical = _canonical_manifest_body(
        manifest.claim_id,
        manifest.title,
        manifest.format,
        manifest.claim_generator,
        manifest.asset_sha256,
        manifest.assertions,
        manifest.signed_at,
    )
    expected_manifest_hash = hashlib.sha256(canonical).hexdigest()
    manifest_ok = hmac.compare_digest(manifest.manifest_sha256, expected_manifest_hash)

    expected_sig = hmac.new(signing_secret.encode("utf-8"), canonical, hashlib.sha256).hexdigest()
    sig_ok = hmac.compare_digest(manifest.signature_hmac_sha256, expected_sig)

    valid = asset_ok and manifest_ok and sig_ok
    reason = None
    if not asset_ok:
        reason = "Asset SHA-256 digest mismatch"
    elif not manifest_ok:
        reason = "Manifest integrity digest mismatch"
    elif not sig_ok:
        reason = "Manifest signature mismatch"

    return VerifyDigestResult(
        valid=valid,
        asset_digest_match=asset_ok,
        manifest_digest_match=manifest_ok,
        signature_match=sig_ok,
        reason=reason,
    )
