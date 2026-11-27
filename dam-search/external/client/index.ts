import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  HybridSearchRequest,
  MediaAssetRecord,
  SQLiteIndexStats,
  ScoredAssetResult,
} from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createDamSearchClient(baseUrl = '/api/dam-search') {
  return {
    async getStats(): Promise<SQLiteIndexStats> {
      const res = await fetch(`${baseUrl}/stats`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async upsertAsset(asset: MediaAssetRecord): Promise<SQLiteIndexStats> {
      const res = await fetch(`${baseUrl}/assets`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(asset),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async search(req: HybridSearchRequest): Promise<ScoredAssetResult[]> {
      const res = await fetch(`${baseUrl}/search`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
