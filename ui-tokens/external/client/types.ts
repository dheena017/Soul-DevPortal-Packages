export type { PackageMeta } from '../../internal/core';

export type TokenType = 'color' | 'spacing' | 'typography' | 'radius' | 'shadow';
export type ThemeMode = 'light' | 'dark';

export interface DesignToken {
  name: string;
  value: string;
  token_type: TokenType;
  description?: string;
}

export interface TokenSet {
  name: string;
  theme: ThemeMode;
  tokens: Record<string, DesignToken>;
}

export interface ResolvedToken {
  name: string;
  raw_value: string;
  resolved_value: string;
  token_type: TokenType;
}

export interface ResolveTokensResponse {
  theme: ThemeMode;
  resolved: Record<string, ResolvedToken>;
  token_count: number;
}

export interface CssExportResponse {
  theme: ThemeMode;
  css: string;
  token_count: number;
}

export interface TokensHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  supported_types: TokenType[];
}
