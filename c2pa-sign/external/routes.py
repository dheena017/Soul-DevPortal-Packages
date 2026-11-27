"""FastAPI public router for @workspace/c2pa-sign."""

from fastapi import APIRouter, HTTPException
from internal.engine import build_c2pa_manifest, verify_c2pa_manifest
from internal.models import (
    C2PAClaimRequest,
    C2PAManifest,
    VerifyDigestRequest,
    VerifyDigestResult,
)

router = APIRouter(prefix="/api/c2pa-sign", tags=["c2pa-sign"])


@router.post("/manifest", response_model=C2PAManifest, status_code=201)
async def build_manifest_endpoint(req: C2PAClaimRequest) -> C2PAManifest:
    """Build and sign a C2PA Content Credentials manifest."""
    try:
        return build_c2pa_manifest(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/verify", response_model=VerifyDigestResult)
async def verify_manifest_endpoint(req: VerifyDigestRequest) -> VerifyDigestResult:
    """Verify a C2PA manifest against an asset digest or UTF-8 payload."""
    payload_bytes = req.payload_utf8.encode("utf-8") if req.payload_utf8 is not None else None
    return verify_c2pa_manifest(
        req.manifest,
        payload_bytes=payload_bytes,
        asset_sha256=req.asset_sha256,
        signing_secret=req.signing_secret,
    )
