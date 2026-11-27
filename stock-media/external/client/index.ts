import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AttributionBundle,
  StockAsset,
  StockSearchRequest,
  StockSearchResponse,
} from './types';

export type {
  AttributionBundle,
  LicenseType,
  MediaType,
  Orientation,
  PackageMeta,
  StockAsset,
  StockSearchRequest,
  StockSearchResponse,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function searchStockMedia(
  req: StockSearchRequest,
  baseUrl = ''
): Promise<StockSearchResponse> {
  const res = await fetch(`${baseUrl}/api/stock-media/search`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to search stock media: ${res.status}`);
  return res.json() as Promise<StockSearchResponse>;
}

export async function getStockAsset(assetId: string, baseUrl = ''): Promise<StockAsset> {
  const res = await fetch(`${baseUrl}/api/stock-media/assets/${encodeURIComponent(assetId)}`);
  if (!res.ok) throw new Error(`Failed to fetch stock asset: ${res.status}`);
  return res.json() as Promise<StockAsset>;
}

export async function getAttributionBundle(
  assetIds: string[],
  baseUrl = ''
): Promise<AttributionBundle> {
  const res = await fetch(`${baseUrl}/api/stock-media/attribution`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(assetIds),
  });
  if (!res.ok) throw new Error(`Failed to build attribution: ${res.status}`);
  return res.json() as Promise<AttributionBundle>;
}
