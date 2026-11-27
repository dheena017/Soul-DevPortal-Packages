import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { MixdownPlan, SeparationPlan, SeparationRequest, StemMixChannel, StemName } from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function resolveActiveStems(channels: StemMixChannel[]): StemName[] {
  const anySolo = channels.some((c) => Boolean(c.solo));
  return channels
    .filter((c) => !c.muted && (!anySolo || Boolean(c.solo)))
    .map((c) => c.stem);
}

export function createStemSplitterClient(baseUrl = '/api/stem-splitter') {
  return {
    async listModels(): Promise<Record<string, string[]>> {
      const res = await fetch(`${baseUrl}/models`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async planSeparation(req: SeparationRequest): Promise<SeparationPlan> {
      const res = await fetch(`${baseUrl}/separate/plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async compileMixdown(channels: StemMixChannel[]): Promise<MixdownPlan> {
      const res = await fetch(`${baseUrl}/mixdown/compile`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(channels),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
