export type { PackageMeta } from '../../internal/core';

export type Role = 'admin' | 'editor' | 'viewer';

export interface AuthHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  kdf: string;
  revoked_tokens: number;
}

export interface RoleCapabilities {
  role: Role;
  actions: string[];
}

export interface PermissionCheckRequest {
  role: Role;
  resource: string;
  action: string;
}

export interface PermissionCheckResult {
  allowed: boolean;
  role: Role;
  resource: string;
  action: string;
  reason: string;
}

export interface BatchPermissionCheckRequest {
  role: Role;
  checks: PermissionCheckRequest[];
}

export interface BatchPermissionCheckResult {
  role: Role;
  all_allowed: boolean;
  results: PermissionCheckResult[];
}

export interface TokenIssueRequest {
  subject: string;
  role: Role;
  ttl_seconds?: number;
}

export interface TokenPayload {
  sub: string;
  role: Role;
  iat: number;
  exp: number;
  jti?: string | null;
}

export interface SignedTokenResponse {
  token: string;
  payload: TokenPayload;
}

export interface VerifyTokenResult {
  valid: boolean;
  payload?: TokenPayload | null;
  error?: string | null;
}

export interface RefreshTokenRequest {
  token: string;
  ttl_seconds?: number;
}

export interface RevokeTokenResult {
  revoked: boolean;
  jti?: string | null;
  error?: string | null;
}

export interface AuthRbacClient {
  health: () => Promise<AuthHealthStatus>;
  listRoles: () => Promise<RoleCapabilities[]>;
  authorize: (req: PermissionCheckRequest) => Promise<PermissionCheckResult>;
  authorizeBatch: (req: BatchPermissionCheckRequest) => Promise<BatchPermissionCheckResult>;
  issueToken: (req: TokenIssueRequest) => Promise<SignedTokenResponse>;
  verifyToken: (token: string) => Promise<VerifyTokenResult>;
  refreshToken: (req: RefreshTokenRequest) => Promise<SignedTokenResponse>;
  revokeToken: (token: string) => Promise<RevokeTokenResult>;
}
