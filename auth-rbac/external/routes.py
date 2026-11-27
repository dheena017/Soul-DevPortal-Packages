"""FastAPI public router and dependency guards for @workspace/auth-rbac."""

from typing import Callable, List, Optional
from fastapi import APIRouter, Depends, Header, HTTPException
from internal.engine import (
    evaluate_permission,
    evaluate_permissions_batch,
    get_health,
    issue_token,
    list_role_capabilities,
    refresh_token,
    revoke_token,
    verify_token,
)
from internal.models import (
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

router = APIRouter(prefix="/api/auth-rbac", tags=["auth-rbac"])

_ROLE_RANK = {"viewer": 1, "editor": 2, "admin": 3}


def _extract_bearer_payload(authorization: Optional[str] = Header(default=None)) -> TokenPayload:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="Missing Bearer token")
    token = authorization.split(" ", 1)[1].strip()
    verified = verify_token(token)
    if not verified.valid or verified.payload is None:
        raise HTTPException(status_code=401, detail=verified.error or "Invalid token")
    return verified.payload


def require_role(min_role: Role) -> Callable[..., TokenPayload]:
    """FastAPI dependency guard requiring at least `min_role`."""

    def _guard(payload: TokenPayload = Depends(_extract_bearer_payload)) -> TokenPayload:
        if _ROLE_RANK[payload.role] < _ROLE_RANK[min_role]:
            raise HTTPException(status_code=403, detail=f"Requires role '{min_role}' or higher")
        return payload

    return _guard


def require_permission(resource: str, action: str) -> Callable[..., TokenPayload]:
    """FastAPI dependency guard checking RBAC permission for (resource, action)."""

    def _guard(payload: TokenPayload = Depends(_extract_bearer_payload)) -> TokenPayload:
        res = evaluate_permission(
            PermissionCheckRequest(role=payload.role, resource=resource, action=action)
        )
        if not res.allowed:
            raise HTTPException(status_code=403, detail=res.reason)
        return payload

    return _guard


@router.get("/health", response_model=AuthHealthStatus)
async def health_check() -> AuthHealthStatus:
    """Report auth-rbac service status."""
    return get_health()


@router.get("/roles", response_model=List[RoleCapabilities])
async def roles_endpoint() -> List[RoleCapabilities]:
    """List all roles and their permitted action sets."""
    return list_role_capabilities()


@router.post("/authorize", response_model=PermissionCheckResult)
async def authorize_endpoint(req: PermissionCheckRequest) -> PermissionCheckResult:
    """Evaluate role-permission matrix for a resource and action."""
    return evaluate_permission(req)


@router.post("/authorize/batch", response_model=BatchPermissionCheckResult)
async def authorize_batch_endpoint(req: BatchPermissionCheckRequest) -> BatchPermissionCheckResult:
    """Evaluate multiple permission checks for a role in a single call."""
    return evaluate_permissions_batch(req)


@router.post("/token/issue", response_model=SignedTokenResponse)
async def issue_token_endpoint(req: TokenIssueRequest) -> SignedTokenResponse:
    """Issue a signed HMAC-SHA256 access token."""
    try:
        return issue_token(req)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/token/verify", response_model=VerifyTokenResult)
async def verify_token_endpoint(req: VerifyTokenRequest) -> VerifyTokenResult:
    """Verify a signed HMAC-SHA256 access token."""
    return verify_token(req.token)


@router.post("/token/refresh", response_model=SignedTokenResponse)
async def refresh_token_endpoint(req: RefreshTokenRequest) -> SignedTokenResponse:
    """Refresh an active token and revoke its previous jti."""
    try:
        return refresh_token(req)
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc)) from exc


@router.post("/token/revoke", response_model=RevokeTokenResult)
async def revoke_token_endpoint(req: RevokeTokenRequest) -> RevokeTokenResult:
    """Revoke a signed access token."""
    return revoke_token(req.token)
