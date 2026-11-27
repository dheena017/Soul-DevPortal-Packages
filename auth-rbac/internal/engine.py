"""Core RBAC permission matrix, PBKDF2 password hashing, and HMAC token signer/verifier."""

import base64
import hashlib
import hmac
import json
import os
import time
import uuid
from typing import Dict, List, Set
from .models import (
    AuthHealthStatus,
    BatchPermissionCheckRequest,
    BatchPermissionCheckResult,
    PermissionCheckRequest,
    PermissionCheckResult,
    RefreshTokenRequest,
    RevokeTokenResult,
    Role,
    RoleCapabilities,
    SignedTokenResponse,
    TokenIssueRequest,
    TokenPayload,
    VerifyTokenResult,
)

_DEFAULT_SECRET = "devportal-rbac-default-signing-key"

_ROLE_PERMISSIONS: Dict[Role, Set[str]] = {
    "admin": {"*"},
    "editor": {"read", "list", "create", "update", "export"},
    "viewer": {"read", "list"},
}

_REVOKED_JTIS: Set[str] = set()


def list_role_capabilities() -> List[RoleCapabilities]:
    """Return all roles and their permitted action sets."""
    return [
        RoleCapabilities(role=role, actions=sorted(actions))
        for role, actions in _ROLE_PERMISSIONS.items()
    ]


def evaluate_permission(req: PermissionCheckRequest) -> PermissionCheckResult:
    """Evaluate whether a role is permitted to perform an action on a resource."""
    allowed_actions = _ROLE_PERMISSIONS.get(req.role, set())
    action = req.action.strip().lower()
    allowed = "*" in allowed_actions or action in allowed_actions
    reason = (
        f"Role '{req.role}' grants '{action}' on '{req.resource}'."
        if allowed
        else f"Role '{req.role}' does not permit '{action}' on '{req.resource}'."
    )
    return PermissionCheckResult(
        allowed=allowed,
        role=req.role,
        resource=req.resource,
        action=action,
        reason=reason,
    )


def evaluate_permissions_batch(req: BatchPermissionCheckRequest) -> BatchPermissionCheckResult:
    """Evaluate multiple permission checks for a role in a single call."""
    results = [
        evaluate_permission(
            PermissionCheckRequest(role=req.role, resource=item.resource, action=item.action)
        )
        for item in req.checks
    ]
    return BatchPermissionCheckResult(
        role=req.role,
        all_allowed=all(r.allowed for r in results),
        results=results,
    )


def hash_password(password: str, salt: bytes | None = None, iterations: int = 100_000) -> str:
    """Derive a PBKDF2-HMAC-SHA256 password hash formatted as `pbkdf2_sha256$iter$salt$hash`."""
    salt_bytes = salt if salt is not None else os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt_bytes, iterations)
    return f"pbkdf2_sha256${iterations}${salt_bytes.hex()}${dk.hex()}"


def verify_password(password: str, encoded_hash: str) -> bool:
    """Verify a plaintext password against a stored PBKDF2-HMAC-SHA256 hash."""
    parts = encoded_hash.split("$")
    if len(parts) != 4 or parts[0] != "pbkdf2_sha256":
        return False
    iterations = int(parts[1])
    salt_bytes = bytes.fromhex(parts[2])
    expected_hex = parts[3]
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt_bytes, iterations)
    return hmac.compare_digest(dk.hex(), expected_hex)


def _b64u_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64u_decode(text: str) -> bytes:
    padding = "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode(text + padding)


def issue_token(
    req: TokenIssueRequest,
    secret: str = _DEFAULT_SECRET,
    now_ts: int | None = None,
) -> SignedTokenResponse:
    """Issue a compact HMAC-SHA256 signed token with subject, role, jti, and expiry."""
    if req.ttl_seconds <= 0:
        raise ValueError("ttl_seconds must be positive")
    iat = int(time.time()) if now_ts is None else now_ts
    payload = TokenPayload(
        sub=req.subject,
        role=req.role,
        iat=iat,
        exp=iat + req.ttl_seconds,
        jti=uuid.uuid4().hex,
    )
    header_b64 = _b64u_encode(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode())
    payload_b64 = _b64u_encode(payload.model_dump_json().encode("utf-8"))
    signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
    sig = hmac.new(secret.encode("utf-8"), signing_input, hashlib.sha256).digest()
    token = f"{header_b64}.{payload_b64}.{_b64u_encode(sig)}"
    return SignedTokenResponse(token=token, payload=payload)


def verify_token(
    token: str,
    secret: str = _DEFAULT_SECRET,
    now_ts: int | None = None,
) -> VerifyTokenResult:
    """Verify HMAC-SHA256 signature, revocation status, and expiration of a compact signed token."""
    parts = token.split(".")
    if len(parts) != 3:
        return VerifyTokenResult(valid=False, error="Malformed token")
    header_b64, payload_b64, sig_b64 = parts
    signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
    expected_sig = _b64u_encode(
        hmac.new(secret.encode("utf-8"), signing_input, hashlib.sha256).digest()
    )
    if not hmac.compare_digest(sig_b64, expected_sig):
        return VerifyTokenResult(valid=False, error="Invalid signature")

    try:
        payload_dict = json.loads(_b64u_decode(payload_b64).decode("utf-8"))
        payload = TokenPayload(**payload_dict)
    except Exception as exc:
        return VerifyTokenResult(valid=False, error=f"Invalid payload: {exc}")

    if payload.jti and payload.jti in _REVOKED_JTIS:
        return VerifyTokenResult(valid=False, payload=payload, error="Token revoked")

    current = int(time.time()) if now_ts is None else now_ts
    if current >= payload.exp:
        return VerifyTokenResult(valid=False, payload=payload, error="Token expired")
    return VerifyTokenResult(valid=True, payload=payload)


def refresh_token(
    req: RefreshTokenRequest,
    secret: str = _DEFAULT_SECRET,
    now_ts: int | None = None,
) -> SignedTokenResponse:
    """Verify an active token, revoke its old jti, and issue a fresh token."""
    verified = verify_token(req.token, secret=secret, now_ts=now_ts)
    if not verified.valid or verified.payload is None:
        raise ValueError(verified.error or "Invalid token")
    if verified.payload.jti:
        _REVOKED_JTIS.add(verified.payload.jti)
    return issue_token(
        TokenIssueRequest(
            subject=verified.payload.sub,
            role=verified.payload.role,
            ttl_seconds=req.ttl_seconds,
        ),
        secret=secret,
        now_ts=now_ts,
    )


def revoke_token(token: str, secret: str = _DEFAULT_SECRET) -> RevokeTokenResult:
    """Revoke a signed token by recording its jti."""
    verified = verify_token(token, secret=secret)
    if verified.payload is None:
        return RevokeTokenResult(revoked=False, error=verified.error or "Invalid token")
    if verified.payload.jti:
        _REVOKED_JTIS.add(verified.payload.jti)
    return RevokeTokenResult(revoked=True, jti=verified.payload.jti)


def get_health() -> AuthHealthStatus:
    """Return service health metadata for auth-rbac."""
    return AuthHealthStatus(revoked_tokens=len(_REVOKED_JTIS))
