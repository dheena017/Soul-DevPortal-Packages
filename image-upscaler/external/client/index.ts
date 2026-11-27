import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  TileGridPlan,
  UpscaleModel,
  UpscaleModelInfo,
  UpscaleRequest,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function computeTileCount(width: number, height: number, tileSize: number): number {
  const tx = Math.ceil(Math.max(1, width) / Math.max(1, tileSize));
  const ty = Math.ceil(Math.max(1, height) / Math.max(1, tileSize));
  return tx * ty;
}

export async function fetchUpscaleModels(
  baseUrl = '',
): Promise<Record<UpscaleModel, UpscaleModelInfo>> {
  const res = await fetch(`${baseUrl}/api/image-upscaler/models`);
  if (!res.ok) throw new Error(`image-upscaler models failed (${res.status})`);
  return (await res.json()) as Record<UpscaleModel, UpscaleModelInfo>;
}

export async function planUpscale(
  req: UpscaleRequest,
  baseUrl = '',
): Promise<TileGridPlan> {
  const res = await fetch(`${baseUrl}/api/image-upscaler/plan-upscale`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`image-upscaler plan-upscale failed (${res.status})`);
  return (await res.json()) as TileGridPlan;
}
