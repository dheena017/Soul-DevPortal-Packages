"""Public facade for workspace-auth-rbac."""

import sys
from pathlib import Path

_pkg_root = Path(__file__).resolve().parent.parent
if str(_pkg_root) in sys.path:
    sys.path.remove(str(_pkg_root))
sys.path.insert(0, str(_pkg_root))

from internal.engine import (  # noqa: E402
    evaluate_permission,
    evaluate_permissions_batch,
    get_health,
    hash_password,
    issue_token,
    list_role_capabilities,
    refresh_token,
    revoke_token,
    verify_password,
    verify_token,
)
from internal.models import (  # noqa: E402
    AuthHealthStatus,
    BatchPermissionCheckRequest,
    BatchPermissionCheckResult,
    PermissionCheckRequest,
    PermissionCheckResult,
    RefreshTokenRequest,
    RevokeTokenRequest,
    RevokeTokenResult,
    Role,
    RoleCapabilities,
    SignedTokenResponse,
    TokenIssueRequest,
    TokenPayload,
    VerifyTokenRequest,
    VerifyTokenResult,
)
from external.routes import require_permission, require_role, router  # noqa: E402

__all__ = [
    "AuthHealthStatus",
    "BatchPermissionCheckRequest",
    "BatchPermissionCheckResult",
    "PermissionCheckRequest",
    "PermissionCheckResult",
    "RefreshTokenRequest",
    "RevokeTokenRequest",
    "RevokeTokenResult",
    "Role",
    "RoleCapabilities",
    "SignedTokenResponse",
    "TokenIssueRequest",
    "TokenPayload",
    "VerifyTokenRequest",
    "VerifyTokenResult",
    "evaluate_permission",
    "evaluate_permissions_batch",
    "get_health",
    "hash_password",
    "issue_token",
    "list_role_capabilities",
    "refresh_token",
    "require_permission",
    "require_role",
    "revoke_token",
    "router",
    "verify_password",
    "verify_token",
]
