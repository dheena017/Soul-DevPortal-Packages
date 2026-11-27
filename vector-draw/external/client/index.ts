import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  BezierPathRequest,
  BezierPathResponse,
  SVGDocumentSpec,
  SanitizeSVGRequest,
  SanitizeSVGResult,
  ViewBox,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function formatViewBox(vb: ViewBox): string {
  return `${vb.min_x} ${vb.min_y} ${vb.width} ${vb.height}`;
}

export async function buildBezierPath(
  req: BezierPathRequest,
  baseUrl = '',
): Promise<BezierPathResponse> {
  const res = await fetch(`${baseUrl}/api/vector-draw/bezier-path`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`vector-draw bezier-path failed (${res.status})`);
  return (await res.json()) as BezierPathResponse;
}

export async function buildSvgDocument(
  doc: SVGDocumentSpec,
  baseUrl = '',
): Promise<string> {
  const res = await fetch(`${baseUrl}/api/vector-draw/build-svg`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(doc),
  });
  if (!res.ok) throw new Error(`vector-draw build-svg failed (${res.status})`);
  return await res.text();
}

export async function sanitizeSvg(
  req: SanitizeSVGRequest,
  baseUrl = '',
): Promise<SanitizeSVGResult> {
  const res = await fetch(`${baseUrl}/api/vector-draw/sanitize-svg`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`vector-draw sanitize-svg failed (${res.status})`);
  return (await res.json()) as SanitizeSVGResult;
}
