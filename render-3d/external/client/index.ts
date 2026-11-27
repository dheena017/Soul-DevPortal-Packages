import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { RenderJobSpec, RenderPresetRequest } from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createRender3dClient(baseUrl = '/api/render-3d') {
  return {
    async listPresets(): Promise<Record<string, Record<string, unknown>>> {
      const res = await fetch(`${baseUrl}/presets`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async planRender(req: RenderPresetRequest): Promise<RenderJobSpec> {
      const res = await fetch(`${baseUrl}/render/plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
