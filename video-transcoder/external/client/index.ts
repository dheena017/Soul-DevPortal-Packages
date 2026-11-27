import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  ABRLadderRung,
  HWAccelBackend,
  TranscodeCommandSpec,
  TranscodeProfile,
  VideoCodec,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function isHardwareAccelerated(backend: HWAccelBackend): boolean {
  return backend !== 'cpu';
}

export function supportsCodecOnBackend(backend: HWAccelBackend, codec: VideoCodec): boolean {
  return !(backend === 'videotoolbox' && codec === 'av1');
}

export async function fetchAbrLadder(
  sourceHeight = 1080,
  baseUrl = '',
): Promise<ABRLadderRung[]> {
  const qs = new URLSearchParams({ source_height: String(sourceHeight) });
  const res = await fetch(`${baseUrl}/api/video-transcoder/abr-ladder?${qs.toString()}`);
  if (!res.ok) throw new Error(`video-transcoder abr-ladder failed (${res.status})`);
  return (await res.json()) as ABRLadderRung[];
}

export async function buildTranscodeCommand(
  profile: TranscodeProfile,
  baseUrl = '',
): Promise<TranscodeCommandSpec> {
  const res = await fetch(`${baseUrl}/api/video-transcoder/build-command`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(profile),
  });
  if (!res.ok) throw new Error(`video-transcoder build-command failed (${res.status})`);
  return (await res.json()) as TranscodeCommandSpec;
}
