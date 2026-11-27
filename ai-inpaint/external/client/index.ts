import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AiInpaintClient,
  InpaintHealthStatus,
  InpaintJobPlan,
  InpaintJobRequest,
  InpaintModelRecommendation,
  InpaintModelRecommendationRequest,
  InpaintModelSpec,
  InpaintTarget,
  KonvaStrokeRequest,
  MaskPoint,
  MaskRegion,
  MaskSvgRequest,
  MaskSvgResult,
} from './types';

export type {
  AiInpaintClient,
  FrameChunk,
  InpaintHealthStatus,
  InpaintJobPlan,
  InpaintJobRequest,
  InpaintModelRecommendation,
  InpaintModelRecommendationRequest,
  InpaintModelSpec,
  InpaintTarget,
  KonvaStrokeRequest,
  MaskBBox,
  MaskPoint,
  MaskRegion,
  MaskShape,
  MaskSvgRequest,
  MaskSvgResult,
  PackageMeta,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function konvaPointsToMaskPoints(flatPoints: number[]): MaskPoint[] {
  if (flatPoints.length % 2 !== 0) {
    throw new Error('flatPoints must have an even length [x1, y1, ...]');
  }
  const pts: MaskPoint[] = [];
  for (let i = 0; i < flatPoints.length; i += 2) {
    pts.push({
      x: Math.max(0, Math.round(flatPoints[i])),
      y: Math.max(0, Math.round(flatPoints[i + 1])),
    });
  }
  return pts;
}

export function computePolygonArea(points: MaskPoint[]): number {
  if (points.length < 3) return 0;
  let area = 0;
  for (let i = 0; i < points.length; i += 1) {
    const j = (i + 1) % points.length;
    area += points[i].x * points[j].y - points[j].x * points[i].y;
  }
  return Math.abs(area) / 2;
}

export async function getAiInpaintHealth(baseUrl = ''): Promise<InpaintHealthStatus> {
  const res = await fetch(`${baseUrl}/api/ai-inpaint/health`);
  if (!res.ok) throw new Error(`Failed to fetch ai-inpaint health: ${res.status}`);
  return res.json() as Promise<InpaintHealthStatus>;
}

export async function listInpaintModels(
  baseUrl = '',
  target?: InpaintTarget
): Promise<InpaintModelSpec[]> {
  const qs = target ? `?target=${encodeURIComponent(target)}` : '';
  const res = await fetch(`${baseUrl}/api/ai-inpaint/models${qs}`);
  if (!res.ok) throw new Error(`Failed to list inpaint models: ${res.status}`);
  return res.json() as Promise<InpaintModelSpec[]>;
}

export async function recommendInpaintModel(
  req: InpaintModelRecommendationRequest,
  baseUrl = ''
): Promise<InpaintModelRecommendation> {
  const res = await fetch(`${baseUrl}/api/ai-inpaint/recommend`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to recommend inpaint model: ${res.status}`);
  return res.json() as Promise<InpaintModelRecommendation>;
}

export async function planInpaintJob(
  req: InpaintJobRequest,
  baseUrl = ''
): Promise<InpaintJobPlan> {
  const res = await fetch(`${baseUrl}/api/ai-inpaint/plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to plan inpaint job: ${res.status}`);
  return res.json() as Promise<InpaintJobPlan>;
}

export async function strokeToMask(
  req: KonvaStrokeRequest,
  baseUrl = ''
): Promise<MaskRegion> {
  const res = await fetch(`${baseUrl}/api/ai-inpaint/stroke-to-mask`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to convert stroke to mask: ${res.status}`);
  return res.json() as Promise<MaskRegion>;
}

export async function renderMaskSvg(
  req: MaskSvgRequest,
  baseUrl = ''
): Promise<MaskSvgResult> {
  const res = await fetch(`${baseUrl}/api/ai-inpaint/mask-svg`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to render mask SVG: ${res.status}`);
  return res.json() as Promise<MaskSvgResult>;
}

export function createAiInpaintClient(baseUrl = ''): AiInpaintClient {
  const prefix = `${baseUrl.replace(/\/$/, '')}/api/ai-inpaint`;

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetch(`${prefix}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...init,
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`ai-inpaint ${path} failed (${res.status}): ${text}`);
    }
    return res.json() as Promise<T>;
  }

  return {
    health: () => request<InpaintHealthStatus>('/health'),
    listModels: (target) => {
      const qs = target ? `?target=${encodeURIComponent(target)}` : '';
      return request<InpaintModelSpec[]>(`/models${qs}`);
    },
    recommendModel: (req) =>
      request<InpaintModelRecommendation>('/recommend', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    planJob: (req) =>
      request<InpaintJobPlan>('/plan', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    strokeToMask: (req: KonvaStrokeRequest) =>
      request<MaskRegion>('/stroke-to-mask', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    maskSvg: (req: MaskSvgRequest) =>
      request<MaskSvgResult>('/mask-svg', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
  };
}
