export type { PackageMeta } from '../../internal/core';

export interface BrandColor {
  name: string;
  hex: string;
}

export interface BrandFonts {
  heading: string;
  body: string;
  mono: string;
}

export interface BrandKitCreate {
  name: string;
  slug: string;
  colors?: BrandColor[];
  fonts?: BrandFonts;
  border_radius_px?: number;
  logo_url?: string | null;
}

export interface BrandKitUpdate {
  name?: string;
  colors?: BrandColor[];
  fonts?: BrandFonts;
  border_radius_px?: number;
  logo_url?: string | null;
}

export interface BrandKit {
  id: string;
  name: string;
  slug: string;
  colors: BrandColor[];
  fonts: BrandFonts;
  border_radius_px: number;
  logo_url?: string | null;
  created_at: string;
  updated_at: string;
}

export interface DeleteBrandKitResponse {
  deleted: boolean;
  id: string;
}

export interface TailwindThemeResponse {
  slug: string;
  css: string;
  token_count: number;
}
