import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  FfmpegFilterResult,
  TextVideoEditPlan,
  TimeRange,
  TranscriptEditRequest,
} from './types';

export type {
  EDLAction,
  EDLCutEntry,
  FfmpegFilterResult,
  PackageMeta,
  TextVideoEditPlan,
  TimeRange,
  TranscriptEditRequest,
  WordToken,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function diffTranscriptToEDL(
  req: TranscriptEditRequest,
  baseUrl = ''
): Promise<TextVideoEditPlan> {
  const res = await fetch(`${baseUrl}/api/text-video-edit/diff-edl`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to compute EDL diff: ${res.status}`);
  return res.json() as Promise<TextVideoEditPlan>;
}

export async function generateFfmpegFilter(
  keptRanges: TimeRange[],
  baseUrl = ''
): Promise<FfmpegFilterResult> {
  const res = await fetch(`${baseUrl}/api/text-video-edit/ffmpeg-filter`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(keptRanges),
  });
  if (!res.ok) throw new Error(`Failed to generate FFmpeg filter: ${res.status}`);
  return res.json() as Promise<FfmpegFilterResult>;
}
