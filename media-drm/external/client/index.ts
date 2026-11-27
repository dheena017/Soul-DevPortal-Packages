import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  DrmHealthStatus,
  LicenseIssueRequest,
  LicenseVerifyResult,
  SignedLicense,
  WatermarkPayload,
  WatermarkResponse,
} from './types';

export type {
  DrmHealthStatus,
  LicenseIssueRequest,
  LicensePolicy,
  LicenseVerifyResult,
  PackageMeta,
  SignedLicense,
  WatermarkPayload,
  WatermarkResponse,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function isLicenseExpired(expiresAt: number, nowSeconds = Math.floor(Date.now() / 1000)): boolean {
  return nowSeconds >= expiresAt;
}

export function meetsHdcpRequirement(deviceLevel: number, minRequiredLevel: number): boolean {
  return deviceLevel >= minRequiredLevel;
}

export async function fetchDrmHealth(baseUrl = ''): Promise<DrmHealthStatus> {
  const res = await fetch(`${baseUrl}/api/media-drm/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<DrmHealthStatus>;
}

export async function issueDrmLicense(
  req: LicenseIssueRequest,
  baseUrl = '',
): Promise<SignedLicense> {
  const res = await fetch(`${baseUrl}/api/media-drm/license/issue`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<SignedLicense>;
}

export async function verifyDrmLicense(
  license: SignedLicense,
  baseUrl = '',
): Promise<LicenseVerifyResult> {
  const res = await fetch(`${baseUrl}/api/media-drm/license/verify`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(license),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<LicenseVerifyResult>;
}

export async function encodeWatermark(
  payload: WatermarkPayload,
  baseUrl = '',
): Promise<WatermarkResponse> {
  const res = await fetch(`${baseUrl}/api/media-drm/watermark/encode`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<WatermarkResponse>;
}
