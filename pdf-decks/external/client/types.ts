export type { PackageMeta } from '../../internal/core';

export type PageSize = 'slide_16_9' | 'a4_portrait' | 'a4_landscape' | 'letter_portrait';
export type SlideLayout = 'title' | 'bullets' | 'two_column' | 'code_block';

export interface SlideSpec {
  title: string;
  layout?: SlideLayout;
  subtitle?: string | null;
  bullets?: string[];
  code?: string | null;
  notes?: string | null;
}

export interface DeckRequest {
  deck_title: string;
  author?: string;
  page_size?: PageSize;
  theme_accent_hex?: string;
  slides: SlideSpec[];
}

export interface HTMLCompileResult {
  page_size: PageSize;
  width_mm: number;
  height_mm: number;
  slide_count: number;
  html: string;
}

export interface DeckRenderPlan {
  page_size: PageSize;
  width_mm: number;
  height_mm: number;
  slide_count: number;
  weasyprint_css_page_rule: string;
  estimated_pdf_kb: number;
  estimated_pptx_kb: number;
}
