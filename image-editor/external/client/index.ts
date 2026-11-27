import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { TransformPipeline, TransformPlan } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function computeFitDimensions(
  srcW: number,
  srcH: number,
  maxW: number,
  maxH: number
): { width: number; height: number } {
  const scale = Math.min(maxW / Math.max(1, srcW), maxH / Math.max(1, srcH));
  return {
    width: Math.max(1, Math.round(srcW * scale)),
    height: Math.max(1, Math.round(srcH * scale)),
  };
}

export async function planImageTransforms(
  pipeline: TransformPipeline,
  baseUrl = '',
): Promise<TransformPlan> {
  const res = await fetch(`${baseUrl}/api/image-editor/plan-transforms`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(pipeline),
  });
  if (!res.ok) throw new Error(`image-editor plan-transforms failed (${res.status})`);
  return (await res.json()) as TransformPlan;
}
