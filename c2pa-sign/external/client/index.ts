import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { C2PAClaimRequest, C2PAManifest, VerifyDigestResult } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function buildC2PAManifest(
  req: C2PAClaimRequest,
  baseUrl = '/api/c2pa-sign'
): Promise<C2PAManifest> {
  const res = await fetch(`${baseUrl}/manifest`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`buildC2PAManifest failed: ${res.status}`);
  return res.json() as Promise<C2PAManifest>;
}

export async function verifyC2PAManifest(
  manifest: C2PAManifest,
  payloadUtf8?: string,
  baseUrl = '/api/c2pa-sign'
): Promise<VerifyDigestResult> {
  const res = await fetch(`${baseUrl}/verify`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ manifest, payload_utf8: payloadUtf8 }),
  });
  if (!res.ok) throw new Error(`verifyC2PAManifest failed: ${res.status}`);
  return res.json() as Promise<VerifyDigestResult>;
}
