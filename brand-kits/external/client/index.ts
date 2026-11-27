import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  BrandKit,
  BrandKitCreate,
  BrandKitUpdate,
  DeleteBrandKitResponse,
  TailwindThemeResponse,
} from './types';

export type {
  BrandColor,
  BrandFonts,
  BrandKit,
  BrandKitCreate,
  BrandKitUpdate,
  DeleteBrandKitResponse,
  PackageMeta,
  TailwindThemeResponse,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function createBrandKit(
  payload: BrandKitCreate,
  baseUrl = ''
): Promise<BrandKit> {
  const res = await fetch(`${baseUrl}/api/brand-kits`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(`Failed to create brand kit: ${res.status}`);
  return res.json() as Promise<BrandKit>;
}

export async function listBrandKits(baseUrl = ''): Promise<BrandKit[]> {
  const res = await fetch(`${baseUrl}/api/brand-kits`);
  if (!res.ok) throw new Error(`Failed to list brand kits: ${res.status}`);
  return res.json() as Promise<BrandKit[]>;
}

export async function getBrandKit(kitId: string, baseUrl = ''): Promise<BrandKit> {
  const res = await fetch(`${baseUrl}/api/brand-kits/${encodeURIComponent(kitId)}`);
  if (!res.ok) throw new Error(`Failed to get brand kit: ${res.status}`);
  return res.json() as Promise<BrandKit>;
}

export async function updateBrandKit(
  kitId: string,
  patch: BrandKitUpdate,
  baseUrl = ''
): Promise<BrandKit> {
  const res = await fetch(`${baseUrl}/api/brand-kits/${encodeURIComponent(kitId)}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(patch),
  });
  if (!res.ok) throw new Error(`Failed to update brand kit: ${res.status}`);
  return res.json() as Promise<BrandKit>;
}

export async function deleteBrandKit(
  kitId: string,
  baseUrl = ''
): Promise<DeleteBrandKitResponse> {
  const res = await fetch(`${baseUrl}/api/brand-kits/${encodeURIComponent(kitId)}`, {
    method: 'DELETE',
  });
  if (!res.ok) throw new Error(`Failed to delete brand kit: ${res.status}`);
  return res.json() as Promise<DeleteBrandKitResponse>;
}

export async function getTailwindTheme(
  kitId: string,
  baseUrl = ''
): Promise<TailwindThemeResponse> {
  const res = await fetch(`${baseUrl}/api/brand-kits/${encodeURIComponent(kitId)}/tailwind-theme`);
  if (!res.ok) throw new Error(`Failed to fetch Tailwind theme: ${res.status}`);
  return res.json() as Promise<TailwindThemeResponse>;
}
