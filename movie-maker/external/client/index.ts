import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { RenderPlan, Resolution, Storyboard, StoryboardValidation } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function estimateTotalDurationSec(board: Storyboard): number {
  let total = 0;
  for (let i = 0; i < board.scenes.length; i++) {
    const scene = board.scenes[i];
    total += scene.duration_sec;
    const t = scene.transition_out;
    if (i < board.scenes.length - 1 && t && (t.kind === 'crossfade' || t.kind === 'wipe_left')) {
      total -= t.duration_sec;
    }
  }
  return Math.max(0, Number(total.toFixed(6)));
}

export async function fetchResolutionPresets(
  baseUrl = '',
): Promise<Record<string, Resolution>> {
  const res = await fetch(`${baseUrl}/api/movie-maker/presets`);
  if (!res.ok) throw new Error(`movie-maker presets failed (${res.status})`);
  return (await res.json()) as Record<string, Resolution>;
}

export async function validateStoryboard(
  board: Storyboard,
  baseUrl = '',
): Promise<StoryboardValidation> {
  const res = await fetch(`${baseUrl}/api/movie-maker/validate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(board),
  });
  if (!res.ok) throw new Error(`movie-maker validate failed (${res.status})`);
  return (await res.json()) as StoryboardValidation;
}

export async function compileRenderPlan(
  board: Storyboard,
  baseUrl = '',
): Promise<RenderPlan> {
  const res = await fetch(`${baseUrl}/api/movie-maker/compile-plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(board),
  });
  if (!res.ok) throw new Error(`movie-maker compile-plan failed (${res.status})`);
  return (await res.json()) as RenderPlan;
}
