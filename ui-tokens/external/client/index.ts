import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  CssExportResponse,
  DesignToken,
  ResolveTokensResponse,
  TokenSet,
  TokensHealthStatus,
} from './types';

export type {
  CssExportResponse,
  DesignToken,
  PackageMeta,
  ResolvedToken,
  ResolveTokensResponse,
  ThemeMode,
  TokenSet,
  TokenType,
  TokensHealthStatus,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function toCssVarName(tokenName: string): string {
  const sanitized = tokenName
    .trim()
    .replace(/[^a-zA-Z0-9_-]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .toLowerCase();
  return `--${sanitized}`;
}

export function buildTokenMap(tokens: DesignToken[]): Record<string, DesignToken> {
  return Object.fromEntries(tokens.map((token) => [token.name, token]));
}

export async function fetchTokensHealth(baseUrl = ''): Promise<TokensHealthStatus> {
  const res = await fetch(`${baseUrl}/api/ui-tokens/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<TokensHealthStatus>;
}

export async function resolveTokens(
  tokenSet: TokenSet,
  baseUrl = '',
): Promise<ResolveTokensResponse> {
  const res = await fetch(`${baseUrl}/api/ui-tokens/resolve`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(tokenSet),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<ResolveTokensResponse>;
}

export async function exportTokensCss(
  tokenSet: TokenSet,
  baseUrl = '',
): Promise<CssExportResponse> {
  const res = await fetch(`${baseUrl}/api/ui-tokens/export/css`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(tokenSet),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<CssExportResponse>;
}
