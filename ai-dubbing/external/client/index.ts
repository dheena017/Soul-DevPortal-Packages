import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  DubbingModelSpec,
  DubbingPlanRequest,
  DubbingPlanResult,
  DubbingStage,
  FfmpegMixPlan,
  FfmpegMixRequest,
  SubtitleExportRequest,
  SubtitleParseRequest,
  TranscriptSegment,
} from './types';

export type {
  DubbingModelSpec,
  DubbingPlanRequest,
  DubbingPlanResult,
  DubbingSegmentPlan,
  DubbingStage,
  FfmpegMixPlan,
  FfmpegMixRequest,
  PackageMeta,
  SpeakerVoiceProfile,
  SubtitleExportRequest,
  SubtitleFormat,
  SubtitleParseRequest,
  TranscriptSegment,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function listDubbingModels(
  baseUrl = '',
  stage?: DubbingStage
): Promise<DubbingModelSpec[]> {
  const qs = stage ? `?stage=${encodeURIComponent(stage)}` : '';
  const res = await fetch(`${baseUrl}/api/ai-dubbing/models${qs}`);
  if (!res.ok) throw new Error(`Failed to list dubbing models: ${res.status}`);
  return res.json() as Promise<DubbingModelSpec[]>;
}

export async function planDubbingJob(
  req: DubbingPlanRequest,
  baseUrl = ''
): Promise<DubbingPlanResult> {
  const res = await fetch(`${baseUrl}/api/ai-dubbing/plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to plan dubbing: ${res.status}`);
  return res.json() as Promise<DubbingPlanResult>;
}

export async function getAtempoChain(
  speedRatio: number,
  baseUrl = ''
): Promise<{ speed_ratio: number; filter: string }> {
  const qs = `?speed_ratio=${encodeURIComponent(String(speedRatio))}`;
  const res = await fetch(`${baseUrl}/api/ai-dubbing/atempo-chain${qs}`);
  if (!res.ok) throw new Error(`Failed to build atempo chain: ${res.status}`);
  return res.json() as Promise<{ speed_ratio: number; filter: string }>;
}

export async function parseSubtitles(
  req: SubtitleParseRequest,
  baseUrl = ''
): Promise<TranscriptSegment[]> {
  const res = await fetch(`${baseUrl}/api/ai-dubbing/subtitles/parse`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to parse subtitles: ${res.status}`);
  return res.json() as Promise<TranscriptSegment[]>;
}

export async function exportSrt(
  req: SubtitleExportRequest,
  baseUrl = ''
): Promise<{ srt: string }> {
  const res = await fetch(`${baseUrl}/api/ai-dubbing/subtitles/export-srt`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to export SRT: ${res.status}`);
  return res.json() as Promise<{ srt: string }>;
}

export async function buildFfmpegMixPlan(
  req: FfmpegMixRequest,
  baseUrl = ''
): Promise<FfmpegMixPlan> {
  const res = await fetch(`${baseUrl}/api/ai-dubbing/ffmpeg-mix`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to build FFmpeg mix plan: ${res.status}`);
  return res.json() as Promise<FfmpegMixPlan>;
}
