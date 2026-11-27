import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { CodeDiffResult, CodeSlideSpec, CodeTimeline } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function computeCodeDiff(
  beforeCode: string,
  afterCode: string,
  language = 'python',
  baseUrl = '/api/code-video'
): Promise<CodeDiffResult> {
  const res = await fetch(`${baseUrl}/diff`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ before_code: beforeCode, after_code: afterCode, language }),
  });
  if (!res.ok) throw new Error(`computeCodeDiff failed: ${res.status}`);
  return res.json() as Promise<CodeDiffResult>;
}

export async function buildCodeTimeline(
  slides: CodeSlideSpec[],
  charsPerSec = 35,
  baseUrl = '/api/code-video'
): Promise<CodeTimeline> {
  const res = await fetch(`${baseUrl}/timeline`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ slides, chars_per_sec: charsPerSec }),
  });
  if (!res.ok) throw new Error(`buildCodeTimeline failed: ${res.status}`);
  return res.json() as Promise<CodeTimeline>;
}
