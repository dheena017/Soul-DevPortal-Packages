import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { FFmpegCommandSpec, ProxyPreset, ProxyProfilePlan, SourceMediaSpec } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function planProxyTranscode(
  source: SourceMediaSpec,
  preset: ProxyPreset = 'edit_720p',
  baseUrl = '/api/media-proxy'
): Promise<ProxyProfilePlan> {
  const res = await fetch(`${baseUrl}/plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ source, preset }),
  });
  if (!res.ok) throw new Error(`planProxyTranscode failed: ${res.status}`);
  return res.json() as Promise<ProxyProfilePlan>;
}

export async function buildFfmpegArgs(
  source: SourceMediaSpec,
  preset: ProxyPreset,
  inputPath: string,
  outputPath: string,
  baseUrl = '/api/media-proxy'
): Promise<FFmpegCommandSpec> {
  const res = await fetch(`${baseUrl}/ffmpeg-args`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ source, preset, input_path: inputPath, output_path: outputPath }),
  });
  if (!res.ok) throw new Error(`buildFfmpegArgs failed: ${res.status}`);
  return res.json() as Promise<FFmpegCommandSpec>;
}
