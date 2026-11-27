import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  ClipItem,
  EDLValidationResult,
  FFmpegBuildRequest,
  FFmpegCommandSpec,
  TimecodeParseRequest,
  TimecodeParseResponse,
  TimelineEDL,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function formatTimecodeMs(seconds: number): string {
  const totalMs = Math.max(0, Math.round(seconds * 1000));
  const ms = totalMs % 1000;
  const totalSec = Math.floor(totalMs / 1000);
  const s = totalSec % 60;
  const totalMin = Math.floor(totalSec / 60);
  const m = totalMin % 60;
  const h = Math.floor(totalMin / 60);
  const pad = (n: number, w = 2) => String(n).padStart(w, '0');
  return `${pad(h)}:${pad(m)}:${pad(s)}.${pad(ms, 3)}`;
}

export function getClipDurationSec(clip: ClipItem): number {
  const speed = clip.speed ?? 1.0;
  return Math.max(0, (clip.out_sec - clip.in_sec) / speed);
}

export async function parseTimecode(
  req: TimecodeParseRequest,
  baseUrl = '',
): Promise<TimecodeParseResponse> {
  const res = await fetch(`${baseUrl}/api/video-editor/parse-timecode`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`video-editor parse-timecode failed (${res.status})`);
  return (await res.json()) as TimecodeParseResponse;
}

export async function validateEdl(
  edl: TimelineEDL,
  baseUrl = '',
): Promise<EDLValidationResult> {
  const res = await fetch(`${baseUrl}/api/video-editor/validate-edl`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(edl),
  });
  if (!res.ok) throw new Error(`video-editor validate-edl failed (${res.status})`);
  return (await res.json()) as EDLValidationResult;
}

export async function buildFfmpegCommand(
  req: FFmpegBuildRequest,
  baseUrl = '',
): Promise<FFmpegCommandSpec> {
  const res = await fetch(`${baseUrl}/api/video-editor/build-ffmpeg`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`video-editor build-ffmpeg failed (${res.status})`);
  return (await res.json()) as FFmpegCommandSpec;
}
