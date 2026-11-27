import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AnalyzeMaskRequest,
  MaskMetrics,
  MattingPlan,
  PlanMattingRequest,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function isForegroundPixel(alpha: number, threshold = 128): boolean {
  return alpha >= threshold;
}

export async function planMatting(
  req: PlanMattingRequest,
  baseUrl = '',
): Promise<MattingPlan> {
  const res = await fetch(`${baseUrl}/api/bg-remover/plan-matting`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`bg-remover plan-matting failed (${res.status})`);
  return (await res.json()) as MattingPlan;
}

export async function analyzeMask(
  req: AnalyzeMaskRequest,
  baseUrl = '',
): Promise<MaskMetrics> {
  const res = await fetch(`${baseUrl}/api/bg-remover/analyze-mask`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`bg-remover analyze-mask failed (${res.status})`);
  return (await res.json()) as MaskMetrics;
}
