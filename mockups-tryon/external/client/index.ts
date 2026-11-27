import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  MockupPlacementRequest,
  MockupPlacementResult,
  MockupSurface,
  TryOnPlan,
  TryOnRequest,
} from './types';

export type {
  FitMode,
  GarmentCategory,
  MockupPlacementRequest,
  MockupPlacementResult,
  MockupSurface,
  PackageMeta,
  TryOnPlan,
  TryOnRequest,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function listMockupSurfaces(baseUrl = ''): Promise<MockupSurface[]> {
  const res = await fetch(`${baseUrl}/api/mockups-tryon/surfaces`);
  if (!res.ok) throw new Error(`Failed to list surfaces: ${res.status}`);
  return res.json() as Promise<MockupSurface[]>;
}

export async function planVirtualTryOn(req: TryOnRequest, baseUrl = ''): Promise<TryOnPlan> {
  const res = await fetch(`${baseUrl}/api/mockups-tryon/plan-tryon`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to plan try-on: ${res.status}`);
  return res.json() as Promise<TryOnPlan>;
}

export async function placeMockupArtwork(
  req: MockupPlacementRequest,
  baseUrl = ''
): Promise<MockupPlacementResult> {
  const res = await fetch(`${baseUrl}/api/mockups-tryon/place-artwork`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to place artwork: ${res.status}`);
  return res.json() as Promise<MockupPlacementResult>;
}
