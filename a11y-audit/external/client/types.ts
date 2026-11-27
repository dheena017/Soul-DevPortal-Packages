export type { PackageMeta } from '../../internal/core';

export type WcagLevel = 'AAA' | 'AA' | 'FAIL';
export type ViolationSeverity = 'critical' | 'serious' | 'moderate';

export interface A11yHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  wcag_standard: string;
}

export interface ContrastRequest {
  foreground: string;
  background: string;
  large_text?: boolean;
}

export interface ContrastResult {
  foreground: string;
  background: string;
  foreground_luminance: number;
  background_luminance: number;
  contrast_ratio: number;
  passes_aa: boolean;
  passes_aaa: boolean;
  level: WcagLevel;
}

export interface ContrastSuggestRequest {
  foreground: string;
  background: string;
  target_level?: 'AA' | 'AAA';
  large_text?: boolean;
}

export interface ContrastSuggestResult {
  original_foreground: string;
  suggested_foreground: string;
  background: string;
  original_ratio: number;
  suggested_ratio: number;
  target_level: 'AA' | 'AAA';
  changed: boolean;
}

export interface ContrastMatrixRequest {
  colors: Record<string, string>;
  large_text?: boolean;
}

export interface ContrastMatrixEntry {
  foreground_name: string;
  background_name: string;
  foreground: string;
  background: string;
  contrast_ratio: number;
  passes_aa: boolean;
  passes_aaa: boolean;
  level: WcagLevel;
}

export interface ContrastMatrixResult {
  total_pairs: number;
  passing_aa_count: number;
  passing_aaa_count: number;
  entries: ContrastMatrixEntry[];
}

export interface DomNodeCheck {
  node_id: string;
  tag: string;
  role?: string;
  aria_label?: string;
  text?: string;
  alt?: string;
  aria_hidden?: boolean;
  tab_index?: number;
  foreground?: string;
  background?: string;
  large_text?: boolean;
}

export interface A11yViolation {
  rule_id: string;
  severity: ViolationSeverity;
  node_id: string;
  wcag_criterion: string;
  message: string;
  suggestion?: string;
}

export interface A11yAuditReport {
  passed: boolean;
  score: number;
  total_checks: number;
  violations: A11yViolation[];
}

export interface A11yAuditClient {
  health: () => Promise<A11yHealthStatus>;
  contrast: (req: ContrastRequest) => Promise<ContrastResult>;
  suggestContrast: (req: ContrastSuggestRequest) => Promise<ContrastSuggestResult>;
  contrastMatrix: (req: ContrastMatrixRequest) => Promise<ContrastMatrixResult>;
  audit: (nodes: DomNodeCheck[]) => Promise<A11yAuditReport>;
  auditHtml: (html: string) => Promise<A11yAuditReport>;
}
