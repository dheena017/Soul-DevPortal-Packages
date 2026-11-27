"""Public facade for workspace-audit-logs."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    AuditLogger,
    get_default_logger,
    get_health,
    mask_pii_dict,
    mask_sensitive_string,
)
from internal.models import (  # noqa: E402
    AuditEventInput,
    AuditHealthStatus,
    AuditQueryResult,
    AuditRecord,
    ChainVerifyResult,
)
from external.routes import router  # noqa: E402

__all__ = [
    "AuditEventInput",
    "AuditHealthStatus",
    "AuditLogger",
    "AuditQueryResult",
    "AuditRecord",
    "ChainVerifyResult",
    "get_default_logger",
    "get_health",
    "mask_pii_dict",
    "mask_sensitive_string",
    "router",
]
