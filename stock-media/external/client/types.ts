export type { PackageMeta } from '../../internal/core';

export type MediaType = 'image' | 'video' | 'audio' | 'vector';
export type LicenseType = 'cc0' | 'royalty_free' | 'attribution_required' | 'editorial';
export type Orientation = 'landscape' | 'portrait' | 'square';

export interface StockAsset {
  id: string;
  title: string;
  provider: string;
  media_type: MediaType;
  width: number;
  height: number;
  duration_sec?: number | null;
  license_type: LicenseType;
  attribution_text: string;
  tags: string[];
  url: string;
}

export interface StockSearchRequest {
  query?: string;
  media_type?: MediaType | null;
  license_types?: LicenseType[] | null;
  min_width?: number;
  min_height?: number;
  orientation?: Orientation | null;
  limit?: number;
}

export interface StockSearchResponse {
  total: number;
  items: StockAsset[];
}

export interface AttributionBundle {
  asset_ids: string[];
  markdown_credits: string;
  html_credits: string;
}
