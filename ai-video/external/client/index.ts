import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AiVideoClient,
  DeploymentTarget,
  SnapResolutionRequest,
  SnapResolutionResult,
  VideoGenRequest,
  VideoHealthStatus,
  VideoModelRecommendation,
  VideoModelRecommendationRequest,
  VideoModelSpec,
  VideoValidationResult,
} from './types';

export type {
  AiVideoClient,
  DeploymentTarget,
  PackageMeta,
  SnapResolutionRequest,
  SnapResolutionResult,
  VideoGenRequest,
  VideoHealthStatus,
  VideoModelRecommendation,
  VideoModelRecommendationRequest,
  VideoModelSpec,
  VideoValidationResult,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function snapDimension(value: number, step = 16): number {
  const safeStep = Math.max(1, Math.round(step));
  return Math.max(safeStep, Math.floor(value / safeStep) * safeStep);
}

export async function getAiVideoHealth(baseUrl = ''): Promise<VideoHealthStatus> {
  const res = await fetch(`${baseUrl}/api/ai-video/health`);
  if (!res.ok) throw new Error(`Failed to fetch ai-video health: ${res.status}`);
  return res.json() as Promise<VideoHealthStatus>;
}

export async function listVideoModels(
  baseUrl = '',
  target?: DeploymentTarget
): Promise<VideoModelSpec[]> {
  const qs = target ? `?target=${encodeURIComponent(target)}` : '';
  const res = await fetch(`${baseUrl}/api/ai-video/models${qs}`);
  if (!res.ok) throw new Error(`Failed to list video models: ${res.status}`);
  return res.json() as Promise<VideoModelSpec[]>;
}

export async function getVideoModel(modelId: string, baseUrl = ''): Promise<VideoModelSpec> {
  const res = await fetch(`${baseUrl}/api/ai-video/models/${encodeURIComponent(modelId)}`);
  if (!res.ok) throw new Error(`Failed to get video model: ${res.status}`);
  return res.json() as Promise<VideoModelSpec>;
}

export async function recommendVideoModel(
  req: VideoModelRecommendationRequest,
  baseUrl = ''
): Promise<VideoModelRecommendation> {
  const res = await fetch(`${baseUrl}/api/ai-video/recommend`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to recommend video model: ${res.status}`);
  return res.json() as Promise<VideoModelRecommendation>;
}

export async function snapVideoResolution(
  req: SnapResolutionRequest,
  baseUrl = ''
): Promise<SnapResolutionResult> {
  const res = await fetch(`${baseUrl}/api/ai-video/snap-resolution`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to snap video resolution: ${res.status}`);
  return res.json() as Promise<SnapResolutionResult>;
}

export async function validateVideoRequest(
  req: VideoGenRequest,
  baseUrl = ''
): Promise<VideoValidationResult> {
  const res = await fetch(`${baseUrl}/api/ai-video/validate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Validation failed: ${res.status}`);
  return res.json() as Promise<VideoValidationResult>;
}

export function createAiVideoClient(baseUrl = ''): AiVideoClient {
  const prefix = `${baseUrl.replace(/\/$/, '')}/api/ai-video`;

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetch(`${prefix}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...init,
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`ai-video ${path} failed (${res.status}): ${text}`);
    }
    return res.json() as Promise<T>;
  }

  return {
    health: () => request<VideoHealthStatus>('/health'),
    listModels: (target) => {
      const qs = target ? `?target=${encodeURIComponent(target)}` : '';
      return request<VideoModelSpec[]>(`/models${qs}`);
    },
    getModel: (modelId) => request<VideoModelSpec>(`/models/${encodeURIComponent(modelId)}`),
    recommendModel: (req) =>
      request<VideoModelRecommendation>('/recommend', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    snapResolution: (req: SnapResolutionRequest) =>
      request<SnapResolutionResult>('/snap-resolution', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    validate: (req) =>
      request<VideoValidationResult>('/validate', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
  };
}
