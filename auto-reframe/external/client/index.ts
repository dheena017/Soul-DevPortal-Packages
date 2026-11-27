import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { CropBoxResult, ReframePlan, ReframeRequest, TargetAspectRatio } from './types';

export type {
  CropBoxResult,
  CropKeyframe,
  PackageMeta,
  ReframePlan,
  ReframeRequest,
  SubjectBBox,
  TargetAspectRatio,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function getCropBox(
  sourceWidth: number,
  sourceHeight: number,
  targetAspect: TargetAspectRatio = '9:16',
  baseUrl = ''
): Promise<CropBoxResult> {
  const qs = `?source_width=${sourceWidth}&source_height=${sourceHeight}&target_aspect=${encodeURIComponent(targetAspect)}`;
  const res = await fetch(`${baseUrl}/api/auto-reframe/crop-box${qs}`);
  if (!res.ok) throw new Error(`Failed to compute crop box: ${res.status}`);
  return res.json() as Promise<CropBoxResult>;
}

export async function planAutoReframe(req: ReframeRequest, baseUrl = ''): Promise<ReframePlan> {
  const res = await fetch(`${baseUrl}/api/auto-reframe/plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to plan auto-reframe: ${res.status}`);
  return res.json() as Promise<ReframePlan>;
}
