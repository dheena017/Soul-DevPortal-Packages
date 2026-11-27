import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  ChapterExportResult,
  ChapterFormat,
  ChapterMarker,
  LoudnormTwoPassPlan,
  MasteringRequest,
} from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createPodcastStudioClient(baseUrl = '/api/podcast-studio') {
  return {
    async getTargets(): Promise<Record<string, Record<string, number>>> {
      const res = await fetch(`${baseUrl}/targets`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async buildLoudnormPlan(req: MasteringRequest): Promise<LoudnormTwoPassPlan> {
      const res = await fetch(`${baseUrl}/mastering/loudnorm-plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async exportChapters(chapters: ChapterMarker[], format: ChapterFormat = 'ffmetadata'): Promise<ChapterExportResult> {
      const res = await fetch(`${baseUrl}/chapters/export`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ chapters, format }),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
