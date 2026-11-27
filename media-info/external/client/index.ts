import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { FFprobePayload, MediaInfoReport } from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createMediaInfoClient(baseUrl = '/api/media-info') {
  return {
    async parseFfprobe(payload: FFprobePayload): Promise<MediaInfoReport> {
      const res = await fetch(`${baseUrl}/parse/ffprobe`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async computeAspectRatio(width: number, height: number): Promise<{ aspect_ratio: string }> {
      const res = await fetch(`${baseUrl}/aspect-ratio`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ width, height }),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
