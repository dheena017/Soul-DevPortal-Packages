import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AuthHealthStatus,
  AuthRbacClient,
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
} from './types';

export type {
  AuthHealthStatus,
  AuthRbacClient,
  BatchPermissionCheckRequest,
  BatchPermissionCheckResult,
  PackageMeta,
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
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

const ROLE_RANK: Record<Role, number> = {
  viewer: 1,
  editor: 2,
  admin: 3,
};

const ROLE_ACTIONS: Record<Role, Set<string>> = {
  admin: new Set(['*']),
  editor: new Set(['read', 'list', 'create', 'update', 'export']),
  viewer: new Set(['read', 'list']),
};

export function hasRoleAtLeast(role: Role, required: Role): boolean {
  return ROLE_RANK[role] >= ROLE_RANK[required];
}

export function canPerformAction(role: Role, action: string): boolean {
  const allowed = ROLE_ACTIONS[role];
  const normalized = action.trim().toLowerCase();
  return allowed.has('*') || allowed.has(normalized);
}

export function parseTokenClaims(token: string): TokenPayload | null {
  const parts = token.split('.');
  if (parts.length !== 3) return null;
  try {
    const padded = parts[1].replace(/-/g, '+').replace(/_/g, '/');
    return JSON.parse(atob(padded)) as TokenPayload;
  } catch {
    return null;
  }
}

export function isTokenExpired(token: string, nowSeconds = Math.floor(Date.now() / 1000)): boolean {
  const claims = parseTokenClaims(token);
  if (!claims || typeof claims.exp !== 'number') return true;
  return nowSeconds >= claims.exp;
}

export function createAuthRbacClient(baseUrl = ''): AuthRbacClient {
  const prefix = `${baseUrl.replace(/\/$/, '')}/api/auth-rbac`;

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetch(`${prefix}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...init,
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`auth-rbac ${path} failed (${res.status}): ${text}`);
    }
    return res.json() as Promise<T>;
  }

  return {
    health: () => request<AuthHealthStatus>('/health'),
    listRoles: () => request<RoleCapabilities[]>('/roles'),
    authorize: (req) =>
      request<PermissionCheckResult>('/authorize', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    authorizeBatch: (req) =>
      request<BatchPermissionCheckResult>('/authorize/batch', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    issueToken: (req) =>
      request<SignedTokenResponse>('/token/issue', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    verifyToken: (token) =>
      request<VerifyTokenResult>('/token/verify', {
        method: 'POST',
        body: JSON.stringify({ token }),
      }),
    refreshToken: (req) =>
      request<SignedTokenResponse>('/token/refresh', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    revokeToken: (token) =>
      request<RevokeTokenResult>('/token/revoke', {
        method: 'POST',
        body: JSON.stringify({ token }),
      }),
  };
}
