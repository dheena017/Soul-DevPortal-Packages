import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { GifCommandSpec, GifExportConfig, GifPreset } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function estimateGifFrameCount(durationSec: number, fps: number): number {
  return Math.max(0, Math.round(durationSec * fps));
}

export async function fetchGifPresets(
  baseUrl = '',
): Promise<Record<string, GifPreset>> {
  const res = await fetch(`${baseUrl}/api/gif-clipper/presets`);
  if (!res.ok) throw new Error(`gif-clipper presets failed (${res.status})`);
  return (await res.json()) as Record<string, GifPreset>;
}

export async function buildGifCommand(
  cfg: GifExportConfig,
  baseUrl = '',
): Promise<GifCommandSpec> {
  const res = await fetch(`${baseUrl}/api/gif-clipper/build-command`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(cfg),
  });
  if (!res.ok) throw new Error(`gif-clipper build-command failed (${res.status})`);
  return (await res.json()) as GifCommandSpec;
}
