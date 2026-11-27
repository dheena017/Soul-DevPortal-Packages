import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { PlatformSpec, PublishPlan, PublishPostRequest } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function listPlatforms(baseUrl = '/api/social-publish'): Promise<PlatformSpec[]> {
  const res = await fetch(`${baseUrl}/platforms`);
  if (!res.ok) throw new Error(`listPlatforms failed: ${res.status}`);
  return res.json() as Promise<PlatformSpec[]>;
}

export async function planSocialPublish(
  req: PublishPostRequest,
  baseUrl = '/api/social-publish'
): Promise<PublishPlan> {
  const res = await fetch(`${baseUrl}/plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`planSocialPublish failed: ${res.status}`);
  return res.json() as Promise<PublishPlan>;
}
