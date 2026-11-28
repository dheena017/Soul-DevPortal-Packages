# @workspace/auth-rbac — Auth, RBAC & Sessions

> **Domain**: 12. Security & Metering · **Layer**: Layer 2 · **Python**: `workspace-auth-rbac`

Role-based access control, PBKDF2-HMAC-SHA256 password hashing, HMAC-SHA256 tokens with refresh/revocation, and FastAPI dependency guards.

## What Is @workspace/auth-rbac Used For?
- **FastAPI Route Protection**: Guard endpoints with `require_role("admin")` and `require_permission(resource, action)` dependencies backed by a role-permission matrix (`admin`, `editor`, `viewer`).
- **Signed Token Lifecycle**: Issue, verify, refresh (with `jti` rotation), and revoke HMAC-SHA256 access tokens via `/api/auth-rbac/token/*` and `createAuthRbacClient`.
- **Client-Side RBAC & Claim Inspection**: Check role hierarchy (`hasRoleAtLeast`), action permissions (`canPerformAction`), and JWT/token expiration (`parseTokenClaims`, `isTokenExpired`) in React 19 without extra network calls.
- **Batch Authorization Checks**: Evaluate multiple `(resource, action)` checks in a single `/authorize/batch` call for rendering complex permission-gated UIs.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`zod`, `react-router`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `aiosqlite`, `pyjwt`, `argon2-cffi`)

## Python Exports (`external/__init__.py`)
- **Router & Guards**: `router`, `require_role`, `require_permission`
- **Functions**: `evaluate_permission`, `evaluate_permissions_batch`, `list_role_capabilities`, `get_health`, `hash_password`, `verify_password`, `issue_token`, `verify_token`, `refresh_token`, `revoke_token`
- **Models / Enums**: `AuthHealthStatus`, `BatchPermissionCheckRequest`, `BatchPermissionCheckResult`, `PermissionCheckRequest`, `PermissionCheckResult`, `RefreshTokenRequest`, `RevokeTokenRequest`, `RevokeTokenResult`, `Role`, `RoleCapabilities`, `SignedTokenResponse`, `TokenIssueRequest`, `TokenPayload`, `VerifyTokenRequest`, `VerifyTokenResult`

## FastAPI Routes (`/api/auth-rbac`)
- `GET /api/auth-rbac/health` -> `AuthHealthStatus` — Report service status and revoked token count.
- `GET /api/auth-rbac/roles` -> `List[RoleCapabilities]` — List all roles and their permitted actions.
- `POST /api/auth-rbac/authorize` -> `PermissionCheckResult` — Evaluate role-permission matrix for a resource and action.
- `POST /api/auth-rbac/authorize/batch` -> `BatchPermissionCheckResult` — Evaluate multiple permission checks in one call.
- `POST /api/auth-rbac/token/issue` -> `SignedTokenResponse` — Issue a signed HMAC-SHA256 access token with `jti`.
- `POST /api/auth-rbac/token/verify` -> `VerifyTokenResult` — Verify signature, expiration, and revocation status.
- `POST /api/auth-rbac/token/refresh` -> `SignedTokenResponse` — Rotate an active token and revoke its previous `jti`.
- `POST /api/auth-rbac/token/revoke` -> `RevokeTokenResult` — Revoke an access token.

## TypeScript Exports (`@workspace/auth-rbac`)
- **Functions**: `getPackageMeta`, `hasRoleAtLeast`, `canPerformAction`, `parseTokenClaims`, `isTokenExpired`, `createAuthRbacClient`
- **Types**: `AuthHealthStatus`, `AuthRbacClient`, `BatchPermissionCheckRequest`, `BatchPermissionCheckResult`, `PackageMeta`, `PermissionCheckRequest`, `PermissionCheckResult`, `RefreshTokenRequest`, `RevokeTokenResult`, `Role`, `RoleCapabilities`, `SignedTokenResponse`, `TokenIssueRequest`, `TokenPayload`, `VerifyTokenResult`

## Quick Start

```ts
import {
  hasRoleAtLeast,
  canPerformAction,
  isTokenExpired,
  createAuthRbacClient,
} from '@workspace/auth-rbac';

const client = createAuthRbacClient('http://localhost:8000');
const allowed = canPerformAction('editor', 'update'); // true
```

```python
from fastapi import Depends, FastAPI
from external import router, require_role, require_permission, TokenPayload

app = FastAPI()
app.include_router(router)

@app.delete("/items/{item_id}")
def delete_item(user: TokenPayload = Depends(require_role("admin"))):
    return {"deleted_by": user.sub}
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_auth_rbac.py` |
| **Demo Run** | `python Preview/run_auth_rbac.py --demo` |
| **JSON Demo** | `python Preview/run_auth_rbac.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
