import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  QRSpecRequest,
  QRSpecResult,
  WatermarkPlacement,
  WatermarkRequest,
} from './types';

export type {
  PackageMeta,
  QRErrorCorrection,
  QRPayloadType,
  QRSpecRequest,
  QRSpecResult,
  WatermarkPlacement,
  WatermarkPosition,
  WatermarkRequest,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function buildWatermarkFilter(
  req: WatermarkRequest,
  baseUrl = ''
): Promise<WatermarkPlacement> {
  const res = await fetch(`${baseUrl}/api/watermark-qr/watermark-filter`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to build watermark filter: ${res.status}`);
  return res.json() as Promise<WatermarkPlacement>;
}

export async function buildQRSpec(req: QRSpecRequest, baseUrl = ''): Promise<QRSpecResult> {
  const res = await fetch(`${baseUrl}/api/watermark-qr/qr-spec`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to build QR spec: ${res.status}`);
  return res.json() as Promise<QRSpecResult>;
}
