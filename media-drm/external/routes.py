"""FastAPI public router for @workspace/media-drm."""

from fastapi import APIRouter, HTTPException
from internal.engine import (
    encode_watermark,
    get_health,
    issue_drm_license,
    verify_drm_license,
)
from internal.models import (
    DrmHealthStatus,
    LicenseIssueRequest,
    LicenseVerifyResult,
    SignedLicense,
    WatermarkPayload,
    WatermarkResponse,
)

router = APIRouter(prefix="/api/media-drm", tags=["media-drm"])


@router.get("/health", response_model=DrmHealthStatus)
async def health_check() -> DrmHealthStatus:
    """Report media-drm service status."""
    return get_health()


@router.post("/license/issue", response_model=SignedLicense)
async def issue_license_endpoint(req: LicenseIssueRequest) -> SignedLicense:
    """Issue a signed DRM playback license."""
    try:
        return issue_drm_license(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/license/verify", response_model=LicenseVerifyResult)
async def verify_license_endpoint(lic: SignedLicense) -> LicenseVerifyResult:
    """Verify a signed DRM playback license."""
    return verify_drm_license(lic)


@router.post("/watermark/encode", response_model=WatermarkResponse)
async def encode_watermark_endpoint(payload: WatermarkPayload) -> WatermarkResponse:
    """Encode a signed forensic session watermark."""
    return encode_watermark(payload)
