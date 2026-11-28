"""Isolated public facade tests for auth-rbac."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import Depends, FastAPI
from fastapi.testclient import TestClient

from external import (
    PermissionCheckRequest,
    TokenPayload,
    evaluate_permission,
    require_permission,
    require_role,
    router,
)


def test_facade_routes_and_guards() -> None:
    app = FastAPI()
    app.include_router(router)

    @app.get("/protected/admin")
    async def admin_only(user: TokenPayload = Depends(require_role("admin"))):
        return {"sub": user.sub}

    @app.post("/protected/doc")
    async def edit_doc(user: TokenPayload = Depends(require_permission("doc", "update"))):
        return {"sub": user.sub}

    client = TestClient(app)

    assert client.get("/api/auth-rbac/health").status_code == 200
    assert len(client.get("/api/auth-rbac/roles").json()) == 3
    assert evaluate_permission(PermissionCheckRequest(role="admin", resource="x", action="y")).allowed is True

    batch_resp = client.post(
        "/api/auth-rbac/authorize/batch",
        json={
            "role": "viewer",
            "checks": [
                {"role": "viewer", "resource": "doc", "action": "read"},
                {"role": "viewer", "resource": "doc", "action": "create"},
            ],
        },
    )
    assert batch_resp.status_code == 200
    assert batch_resp.json()["all_allowed"] is False

    issue_resp = client.post(
        "/api/auth-rbac/token/issue",
        json={"subject": "alice", "role": "editor", "ttl_seconds": 300},
    )
    assert issue_resp.status_code == 200
    token = issue_resp.json()["token"]

    assert client.post("/api/auth-rbac/token/verify", json={"token": token}).json()["valid"] is True
    assert client.post("/protected/doc", headers={"Authorization": f"Bearer {token}"}).status_code == 200
    assert client.get("/protected/admin", headers={"Authorization": f"Bearer {token}"}).status_code == 403

    refresh_resp = client.post("/api/auth-rbac/token/refresh", json={"token": token, "ttl_seconds": 600})
    assert refresh_resp.status_code == 200
    new_token = refresh_resp.json()["token"]
    assert client.post("/api/auth-rbac/token/verify", json={"token": token}).json()["valid"] is False

    revoke_resp = client.post("/api/auth-rbac/token/revoke", json={"token": new_token})
    assert revoke_resp.json()["revoked"] is True
    assert client.post("/api/auth-rbac/token/verify", json={"token": new_token}).json()["valid"] is False


def test_preview_runner() -> None:
    """Verify Preview/run_auth_rbac.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_auth_rbac.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_auth_rbac", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_routes_and_guards()
    print("OK external: auth-rbac")
