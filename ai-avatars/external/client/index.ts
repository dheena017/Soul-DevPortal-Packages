import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AiAvatarsClient,
  AvatarEngineTarget,
  AvatarHealthStatus,
  AvatarModelRecommendation,
  AvatarModelRecommendationRequest,
  AvatarRenderPlan,
  AvatarRenderPlanRequest,
  LipSyncModelSpec,
  VisemeCue,
  VrmExpressionTrack,
  VrmTrackRequest,
} from './types';

export type {
  AiAvatarsClient,
  AvatarEngineTarget,
  AvatarHealthStatus,
  AvatarModelRecommendation,
  AvatarModelRecommendationRequest,
  AvatarRenderPlan,
  AvatarRenderPlanRequest,
  EmotionTag,
  LipSyncModelSpec,
  PackageMeta,
  VisemeCue,
  VrmExpressionTrack,
  VrmKeyframe,
  VrmTrackRequest,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function getAiAvatarsHealth(baseUrl = ''): Promise<AvatarHealthStatus> {
  const res = await fetch(`${baseUrl}/api/ai-avatars/health`);
  if (!res.ok) throw new Error(`Failed to fetch ai-avatars health: ${res.status}`);
  return res.json() as Promise<AvatarHealthStatus>;
}

export async function listAvatarModels(
  baseUrl = '',
  target?: AvatarEngineTarget
): Promise<LipSyncModelSpec[]> {
  const qs = target ? `?target=${encodeURIComponent(target)}` : '';
  const res = await fetch(`${baseUrl}/api/ai-avatars/models${qs}`);
  if (!res.ok) throw new Error(`Failed to list avatar models: ${res.status}`);
  return res.json() as Promise<LipSyncModelSpec[]>;
}

export async function planAvatarLipSync(
  req: AvatarRenderPlanRequest,
  baseUrl = ''
): Promise<AvatarRenderPlan> {
  const res = await fetch(`${baseUrl}/api/ai-avatars/plan-lipsync`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to plan lip-sync: ${res.status}`);
  return res.json() as Promise<AvatarRenderPlan>;
}

export async function recommendAvatarModel(
  req: AvatarModelRecommendationRequest,
  baseUrl = ''
): Promise<AvatarModelRecommendation> {
  const res = await fetch(`${baseUrl}/api/ai-avatars/recommend`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to recommend avatar model: ${res.status}`);
  return res.json() as Promise<AvatarModelRecommendation>;
}

export async function extractVisemes(
  scriptText: string,
  durationMs = 3000,
  baseUrl = ''
): Promise<VisemeCue[]> {
  const qs = `?script_text=${encodeURIComponent(scriptText)}&duration_ms=${durationMs}`;
  const res = await fetch(`${baseUrl}/api/ai-avatars/visemes${qs}`, { method: 'POST' });
  if (!res.ok) throw new Error(`Failed to extract visemes: ${res.status}`);
  return res.json() as Promise<VisemeCue[]>;
}

export async function generateVrmTracks(
  req: VrmTrackRequest,
  baseUrl = ''
): Promise<VrmExpressionTrack> {
  const res = await fetch(`${baseUrl}/api/ai-avatars/vrm-tracks`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to generate VRM tracks: ${res.status}`);
  return res.json() as Promise<VrmExpressionTrack>;
}

/** Sample the active VisemeCue at a playback timestamp (for requestAnimationFrame / audio sync). */
export function sampleVisemeAtTime(cues: VisemeCue[], timeMs: number): VisemeCue | null {
  if (!cues.length || timeMs < 0) return null;
  for (const cue of cues) {
    if (timeMs >= cue.start_ms && timeMs < cue.end_ms) {
      return cue;
    }
  }
  const last = cues[cues.length - 1];
  return timeMs === last.end_ms ? last : null;
}

export function createAiAvatarsClient(baseUrl = ''): AiAvatarsClient {
  const prefix = `${baseUrl.replace(/\/$/, '')}/api/ai-avatars`;

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetch(`${prefix}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...init,
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`ai-avatars ${path} failed (${res.status}): ${text}`);
    }
    return res.json() as Promise<T>;
  }

  return {
    health: () => request<AvatarHealthStatus>('/health'),
    listModels: (target) => {
      const qs = target ? `?target=${encodeURIComponent(target)}` : '';
      return request<LipSyncModelSpec[]>(`/models${qs}`);
    },
    recommendModel: (req) =>
      request<AvatarModelRecommendation>('/recommend', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    planLipSync: (req) =>
      request<AvatarRenderPlan>('/plan-lipsync', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
    extractVisemes: (scriptText, durationMs = 3000) => {
      const qs = `?script_text=${encodeURIComponent(scriptText)}&duration_ms=${durationMs}`;
      return request<VisemeCue[]>(`/visemes${qs}`, { method: 'POST' });
    },
    generateVrmTracks: (req) =>
      request<VrmExpressionTrack>('/vrm-tracks', {
        method: 'POST',
        body: JSON.stringify(req),
      }),
  };
}
