"""Isolated internal unit tests for auth-rbac."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    evaluate_permission,
    evaluate_permissions_batch,
    hash_password,
    issue_token,
    list_role_capabilities,
    refresh_token,
    revoke_token,
    verify_password,
    verify_token,
)
from internal.models import (
    BatchPermissionCheckRequest,
    PermissionCheckRequest,
    RefreshTokenRequest,
    TokenIssueRequest,
)


def test_rbac_matrix_and_batch() -> None:
    assert evaluate_permission(PermissionCheckRequest(role="viewer", resource="doc", action="read")).allowed is True
    assert evaluate_permission(PermissionCheckRequest(role="viewer", resource="doc", action="delete")).allowed is False
    assert evaluate_permission(PermissionCheckRequest(role="editor", resource="doc", action="update")).allowed is True
    assert evaluate_permission(PermissionCheckRequest(role="admin", resource="billing", action="delete")).allowed is True

    caps = list_role_capabilities()
    assert len(caps) == 3

    batch = evaluate_permissions_batch(
        BatchPermissionCheckRequest(
            role="editor",
            checks=[
                PermissionCheckRequest(role="editor", resource="doc", action="read"),
                PermissionCheckRequest(role="editor", resource="doc", action="delete"),
            ],
        )
    )
    assert batch.all_allowed is False
    assert [r.allowed for r in batch.results] == [True, False]


def test_pbkdf2_hmac_refresh_and_revoke() -> None:
    hashed = hash_password("s3cr3t-pass", iterations=10_000)
    assert verify_password("s3cr3t-pass", hashed) is True
    assert verify_password("wrong-pass", hashed) is False

    issued = issue_token(TokenIssueRequest(subject="user-1", role="editor", ttl_seconds=60), now_ts=1000)
    ok = verify_token(issued.token, now_ts=1030)
    assert ok.valid is True
    assert ok.payload is not None and ok.payload.sub == "user-1"

    refreshed = refresh_token(RefreshTokenRequest(token=issued.token, ttl_seconds=120), now_ts=1030)
    assert refreshed.token != issued.token
    assert verify_token(issued.token, now_ts=1030).error == "Token revoked"
    assert verify_token(refreshed.token, now_ts=1030).valid is True

    rev = revoke_token(refreshed.token)
    assert rev.revoked is True
    assert verify_token(refreshed.token, now_ts=1030).error == "Token revoked"

    issued2 = issue_token(TokenIssueRequest(subject="user-2", role="viewer", ttl_seconds=60), now_ts=1000)
    expired = verify_token(issued2.token, now_ts=1060)
    assert expired.valid is False
    assert expired.error == "Token expired"

    tampered = issued2.token[:-2] + "xx"
    assert verify_token(tampered, now_ts=1030).valid is False


if __name__ == "__main__":
    test_rbac_matrix_and_batch()
    test_pbkdf2_hmac_refresh_and_revoke()
    print("OK internal: auth-rbac")
