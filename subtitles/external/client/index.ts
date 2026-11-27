import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  ConvertSubtitleRequest,
  ConvertSubtitleResponse,
  KaraokeGroupRequest,
  ReadabilityReport,
  SubtitleCue,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function computeCueCps(cue: SubtitleCue): number {
  const dur = Math.max(0.001, cue.end_sec - cue.start_sec);
  const chars = cue.text.replace(/\n/g, ' ').trim().length;
  return Number((chars / dur).toFixed(2));
}

export async function convertSubtitles(
  req: ConvertSubtitleRequest,
  baseUrl = '',
): Promise<ConvertSubtitleResponse> {
  const res = await fetch(`${baseUrl}/api/subtitles/convert`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`subtitles convert failed (${res.status})`);
  return (await res.json()) as ConvertSubtitleResponse;
}

export async function checkReadability(
  cues: SubtitleCue[],
  baseUrl = '',
): Promise<ReadabilityReport> {
  const res = await fetch(`${baseUrl}/api/subtitles/check-readability`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(cues),
  });
  if (!res.ok) throw new Error(`subtitles check-readability failed (${res.status})`);
  return (await res.json()) as ReadabilityReport;
}

export async function groupKaraokeWords(
  req: KaraokeGroupRequest,
  baseUrl = '',
): Promise<SubtitleCue[]> {
  const res = await fetch(`${baseUrl}/api/subtitles/group-words`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`subtitles group-words failed (${res.status})`);
  return (await res.json()) as SubtitleCue[];
}
