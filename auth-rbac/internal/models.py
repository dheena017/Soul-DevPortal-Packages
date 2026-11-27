"""Pydantic schemas for auth-rbac."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field

Role = Literal["admin", "editor", "viewer"]


class PermissionCheckRequest(BaseModel):
    role: Role
    resource: str
    action: str


class PermissionCheckResult(BaseModel):
    allowed: bool
    role: Role
    resource: str
    action: str
    reason: str


class BatchPermissionCheckRequest(BaseModel):
    role: Role
    checks: List[PermissionCheckRequest] = Field(min_length=1)


class BatchPermissionCheckResult(BaseModel):
    role: Role
    all_allowed: bool
    results: List[PermissionCheckResult]


class RoleCapabilities(BaseModel):
    role: Role
    actions: List[str]


class TokenIssueRequest(BaseModel):
    subject: str
    role: Role
    ttl_seconds: int = 3600


class TokenPayload(BaseModel):
    sub: str
    role: Role
    iat: int
    exp: int
    jti: Optional[str] = None


class SignedTokenResponse(BaseModel):
    token: str
    payload: TokenPayload


class VerifyTokenRequest(BaseModel):
    token: str


class VerifyTokenResult(BaseModel):
    valid: bool
    payload: Optional[TokenPayload] = None
    error: Optional[str] = None


class RefreshTokenRequest(BaseModel):
    token: str
    ttl_seconds: int = 3600


class RevokeTokenRequest(BaseModel):
    token: str


class RevokeTokenResult(BaseModel):
    revoked: bool
    jti: Optional[str] = None
    error: Optional[str] = None


class AuthHealthStatus(BaseModel):
    package: str = "auth-rbac"
    domain: str = "12. Security, Auth & Billing"
    status: Literal["ok"] = "ok"
    kdf: str = "pbkdf2_hmac_sha256"
    revoked_tokens: int = 0
