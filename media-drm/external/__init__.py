"""Public facade for workspace-media-drm."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    decode_watermark,
    encode_watermark,
    get_health,
    issue_drm_license,
    verify_drm_license,
)
from internal.models import (  # noqa: E402
    DrmHealthStatus,
    LicenseIssueRequest,
    LicensePolicy,
    LicenseVerifyResult,
    SignedLicense,
    WatermarkPayload,
    WatermarkResponse,
)
from external.routes import router  # noqa: E402

__all__ = [
    "DrmHealthStatus",
    "LicenseIssueRequest",
    "LicensePolicy",
    "LicenseVerifyResult",
    "SignedLicense",
    "WatermarkPayload",
    "WatermarkResponse",
    "decode_watermark",
    "encode_watermark",
    "get_health",
    "issue_drm_license",
    "router",
    "verify_drm_license",
]
