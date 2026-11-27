"""Public facade for workspace-c2pa-sign."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    build_c2pa_manifest,
    compute_sha256_bytes,
    verify_c2pa_manifest,
)
from internal.models import (  # noqa: E402
    C2PAAssertion,
    C2PAClaimRequest,
    C2PAManifest,
    VerifyDigestRequest,
    VerifyDigestResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "C2PAAssertion",
    "C2PAClaimRequest",
    "C2PAManifest",
    "VerifyDigestRequest",
    "VerifyDigestResult",
    "build_c2pa_manifest",
    "compute_sha256_bytes",
    "router",
    "verify_c2pa_manifest",
]
