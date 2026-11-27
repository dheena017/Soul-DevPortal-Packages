import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { ConversionPlan, ConversionRequest, FormatCapability, LODPlanResult, MeshStats } from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createViewer3dClient(baseUrl = '/api/viewer-3d') {
  return {
    async listFormats(): Promise<FormatCapability[]> {
      const res = await fetch(`${baseUrl}/formats`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async planConversion(req: ConversionRequest): Promise<ConversionPlan> {
      const res = await fetch(`${baseUrl}/convert/plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async planLod(stats: MeshStats): Promise<LODPlanResult> {
      const res = await fetch(`${baseUrl}/lod/plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(stats),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
