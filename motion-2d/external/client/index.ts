import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  EvaluateRequest,
  EvaluateResponse,
  LottieSummary,
  LottieValidationRequest,
  SampleLayerRequest,
  SampledFrame,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function lerpScalar(a: number, b: number, t: number): number {
  const clamped = Math.max(0, Math.min(1, t));
  return a + (b - a) * clamped;
}

export async function evaluateProperty(
  req: EvaluateRequest,
  baseUrl = '',
): Promise<EvaluateResponse> {
  const res = await fetch(`${baseUrl}/api/motion-2d/evaluate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`motion-2d evaluate failed (${res.status})`);
  return (await res.json()) as EvaluateResponse;
}

export async function sampleLayer(
  req: SampleLayerRequest,
  baseUrl = '',
): Promise<SampledFrame[]> {
  const res = await fetch(`${baseUrl}/api/motion-2d/sample-layer`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`motion-2d sample-layer failed (${res.status})`);
  return (await res.json()) as SampledFrame[];
}

export async function validateLottie(
  req: LottieValidationRequest,
  baseUrl = '',
): Promise<LottieSummary> {
  const res = await fetch(`${baseUrl}/api/motion-2d/validate-lottie`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`motion-2d validate-lottie failed (${res.status})`);
  return (await res.json()) as LottieSummary;
}
