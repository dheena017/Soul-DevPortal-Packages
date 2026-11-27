import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  A11yAuditClient,
  A11yAuditReport,
  A11yHealthStatus,
  ContrastMatrixRequest,
  ContrastMatrixResult,
  ContrastRequest,
  ContrastResult,
  ContrastSuggestRequest,
  ContrastSuggestResult,
  DomNodeCheck,
  WcagLevel,
} from './types';

export type {
  A11yAuditClient,
  A11yAuditReport,
  A11yHealthStatus,
  A11yViolation,
  ContrastMatrixEntry,
  ContrastMatrixRequest,
  ContrastMatrixResult,
  ContrastRequest,
  ContrastResult,
  ContrastSuggestRequest,
  ContrastSuggestResult,
  DomNodeCheck,
  PackageMeta,
  ViolationSeverity,
  WcagLevel,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function parseHexColor(hex: string): [number, number, number] {
  const clean = hex.trim().replace(/^#/, '');
  const full =
    clean.length === 3
      ? clean
          .split('')
          .map((c) => c + c)
          .join('')
      : clean;
  if (!/^[0-9a-fA-F]{6}$/.test(full)) {
    throw new Error(`Invalid hex color: ${hex}`);
  }
  return [
    parseInt(full.slice(0, 2), 16),
    parseInt(full.slice(2, 4), 16),
    parseInt(full.slice(4, 6), 16),
  ];
}

function linearizeChannel(channel255: number): number {
  const c = channel255 / 255;
  return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
}

export function relativeLuminance(hex: string): number {
  const [r, g, b] = parseHexColor(hex);
  return (
    0.2126 * linearizeChannel(r) +
    0.7152 * linearizeChannel(g) +
    0.0722 * linearizeChannel(b)
  );
}

export function contrastRatio(foreground: string, background: string): number {
  const lFg = relativeLuminance(foreground);
  const lBg = relativeLuminance(background);
  const lighter = Math.max(lFg, lBg);
  const darker = Math.min(lFg, lBg);
  return Math.round(((lighter + 0.05) / (darker + 0.05)) * 100) / 100;
}

export function meetsWcagAA(ratio: number, largeText = false): boolean {
  return ratio >= (largeText ? 3.0 : 4.5);
}

export function meetsWcagAAA(ratio: number, largeText = false): boolean {
  return ratio >= (largeText ? 4.5 : 7.0);
}

export function evaluateContrast(req: ContrastRequest): ContrastResult {
  const largeText = Boolean(req.large_text);
  const lFg = relativeLuminance(req.foreground);
  const lBg = relativeLuminance(req.background);
  const ratio = contrastRatio(req.foreground, req.background);
  const passesAA = meetsWcagAA(ratio, largeText);
  const passesAAA = meetsWcagAAA(ratio, largeText);
  const level: WcagLevel = passesAAA ? 'AAA' : passesAA ? 'AA' : 'FAIL';

  return {
    foreground: req.foreground,
    background: req.background,
    foreground_luminance: Math.round(lFg * 10000) / 10000,
    background_luminance: Math.round(lBg * 10000) / 10000,
    contrast_ratio: ratio,
    passes_aa: passesAA,
    passes_aaa: passesAAA,
    level,
  };
}

function rgbToHex(r: number, g: number, b: number): string {
  const toHex = (n: number) => Math.max(0, Math.min(255, n)).toString(16).padStart(2, '0');
  return `#${toHex(r)}${toHex(g)}${toHex(b)}`;
}

export function suggestAccessibleColor(req: ContrastSuggestRequest): ContrastSuggestResult {
  const targetLevel = req.target_level ?? 'AA';
  const largeText = Boolean(req.large_text);
  const current = evaluateContrast({
    foreground: req.foreground,
    background: req.background,
    large_text: largeText,
  });
  const targetRatio =
    targetLevel === 'AAA' ? (largeText ? 4.5 : 7.0) : largeText ? 3.0 : 4.5;

  if (current.contrast_ratio >= targetRatio) {
    return {
      original_foreground: req.foreground,
      suggested_foreground: req.foreground,
      background: req.background,
      original_ratio: current.contrast_ratio,
      suggested_ratio: current.contrast_ratio,
      target_level: targetLevel,
      changed: false,
    };
  }

  const [r, g, b] = parseHexColor(req.foreground);
  const lBg = relativeLuminance(req.background);
  const targetRgb: [number, number, number] = lBg >= 0.179 ? [0, 0, 0] : [255, 255, 255];

  let bestHex = rgbToHex(...targetRgb);
  let bestRatio = contrastRatio(bestHex, req.background);
  let low = 0;
  let high = 1;

  for (let i = 0; i < 20; i += 1) {
    const mid = (low + high) / 2;
    const candHex = rgbToHex(
      Math.round(r + (targetRgb[0] - r) * mid),
      Math.round(g + (targetRgb[1] - g) * mid),
      Math.round(b + (targetRgb[2] - b) * mid),
    );
    const candRatio = contrastRatio(candHex, req.background);
    if (candRatio >= targetRatio) {
      bestHex = candHex;
      bestRatio = candRatio;
      high = mid;
    } else {
      low = mid;
    }
  }

  return {
    original_foreground: req.foreground,
    suggested_foreground: bestHex,
    background: req.background,
    original_ratio: current.contrast_ratio,
    suggested_ratio: bestRatio,
    target_level: targetLevel,
    changed: true,
  };
}

export function createA11yAuditClient(baseUrl = ''): A11yAuditClient {
  const prefix = `${baseUrl.replace(/\/$/, '')}/api/a11y-audit`;

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetch(`${prefix}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...init,
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`a11y-audit ${path} failed (${res.status}): ${text}`);
    }
    return res.json() as Promise<T>;
  }

  return {
    health: () => request<A11yHealthStatus>('/health'),
    contrast: (req) =>
      request<ContrastResult>('/contrast', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    suggestContrast: (req) =>
      request<ContrastSuggestResult>('/contrast/suggest', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    contrastMatrix: (req) =>
      request<ContrastMatrixResult>('/contrast/matrix', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    audit: (nodes: DomNodeCheck[]) =>
      request<A11yAuditReport>('/audit', {
        method: 'POST',
        body: JSON.stringify(nodes),
      }),
    auditHtml: (html: string) =>
      request<A11yAuditReport>('/audit-html', {
        method: 'POST',
        body: JSON.stringify({ html }),
      }),
  };
}
