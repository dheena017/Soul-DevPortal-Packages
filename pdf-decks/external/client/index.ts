import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { DeckRenderPlan, DeckRequest, HTMLCompileResult } from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createPdfDecksClient(baseUrl = '/api/pdf-decks') {
  return {
    async listPageSizes(): Promise<Record<string, { width_mm: number; height_mm: number }>> {
      const res = await fetch(`${baseUrl}/page-sizes`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async compileHtml(req: DeckRequest): Promise<HTMLCompileResult> {
      const res = await fetch(`${baseUrl}/deck/compile-html`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async planDeck(req: DeckRequest): Promise<DeckRenderPlan> {
      const res = await fetch(`${baseUrl}/deck/plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
