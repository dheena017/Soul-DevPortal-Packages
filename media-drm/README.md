# @workspace/media-drm — Media DRM & Encryption

> **Domain**: 12. Security & Metering · **Layer**: Layer 2 · **Python**: `workspace-media-drm`

WebCrypto + HLS AES-128 segment encryption and signed URLs.

## What Is @workspace/media-drm Used For?
- **Signed Playback License Issuance**: Issue and verify HMAC-SHA256 DRM playback licenses (`issueDrmLicense`, `verifyDrmLicense`) bound to user, device, and asset IDs.
- **HDCP & Offline Policy Enforcement**: Validate device HDCP levels (`meetsHdcpRequirement`) and license expiration (`isLicenseExpired`) before starting `hls.js` playback.
- **Forensic Session Watermarking**: Encode tamper-evident user/session watermarks (`encodeWatermark`) for leak tracing in protected video streams.
- **Encrypted HLS Delivery**: Pair WebCrypto AES-128 segment encryption on the client with FastAPI license policy verification on the backend.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`hls.js`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `cryptography`)

## Python Exports (`media_drm.external`)
- **Router**: `router`
- **Functions / Classes**: `decode_watermark`, `encode_watermark`, `get_health`, `issue_drm_license`, `verify_drm_license`
- **Models / Enums**: `DrmHealthStatus`, `LicenseIssueRequest`, `LicensePolicy`, `LicenseVerifyResult`, `SignedLicense`, `WatermarkPayload`, `WatermarkResponse`

## FastAPI Routes
- `GET /api/media-drm/health` -> `DrmHealthStatus` — Report media-drm service status.
- `POST /api/media-drm/license/issue` -> `SignedLicense` — Issue a signed DRM playback license.
- `POST /api/media-drm/license/verify` -> `LicenseVerifyResult` — Verify a signed DRM playback license.
- `POST /api/media-drm/watermark/encode` -> `WatermarkResponse` — Encode a signed forensic session watermark.

## TypeScript Exports (`@workspace/media-drm`)
- **Functions**: `getPackageMeta`, `isLicenseExpired`, `meetsHdcpRequirement`, `fetchDrmHealth`, `issueDrmLicense`, `verifyDrmLicense`, `encodeWatermark`
- **Types**: `DrmHealthStatus`, `LicenseIssueRequest`, `LicensePolicy`, `LicenseVerifyResult`, `PackageMeta`, `SignedLicense`, `WatermarkPayload`, `WatermarkResponse`

## Quick Start

```ts
import { getPackageMeta, isLicenseExpired, meetsHdcpRequirement } from '@workspace/media-drm';
```

```python
from media_drm.external import router, issue_drm_license, verify_drm_license, encode_watermark
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_media_drm.py` |
| **Demo Run** | `python Preview/run_media_drm.py --demo` |
| **JSON Demo** | `python Preview/run_media_drm.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
