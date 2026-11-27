import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  ChromakeyConfig,
  MaskPolygon,
  MaskValidationResult,
  RGBColor,
  SmoothTrackRequest,
  StabilizationPlan,
  VFXFilterResult,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function rgbToHex(color: RGBColor): string {
  const toHex = (v: number) => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2, '0');
  return `#${toHex(color.r)}${toHex(color.g)}${toHex(color.b)}`;
}

export async function buildChromakey(
  cfg: ChromakeyConfig,
  baseUrl = '',
): Promise<VFXFilterResult> {
  const res = await fetch(`${baseUrl}/api/vfx-engine/chromakey`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(cfg),
  });
  if (!res.ok) throw new Error(`vfx-engine chromakey failed (${res.status})`);
  return (await res.json()) as VFXFilterResult;
}

export async function validateMask(
  mask: MaskPolygon,
  baseUrl = '',
): Promise<MaskValidationResult> {
  const res = await fetch(`${baseUrl}/api/vfx-engine/validate-mask`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(mask),
  });
  if (!res.ok) throw new Error(`vfx-engine validate-mask failed (${res.status})`);
  return (await res.json()) as MaskValidationResult;
}

export async function smoothTrack(
  req: SmoothTrackRequest,
  baseUrl = '',
): Promise<StabilizationPlan> {
  const res = await fetch(`${baseUrl}/api/vfx-engine/smooth-track`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`vfx-engine smooth-track failed (${res.status})`);
  return (await res.json()) as StabilizationPlan;
}
