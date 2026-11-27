import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AudioCleanupHealthStatus,
  AudioMetrics,
  CleanupConfig,
  CleanupJobRecord,
  CleanupPipelinePlan,
  CleanupRecommendation,
  NoiseFloorEstimate,
  PcmProcessRequest,
  PcmProcessResult,
} from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function calculateSnrDb(speechRmsDb: number, noiseFloorDb: number): number {
  return Number(Math.max(0, speechRmsDb - noiseFloorDb).toFixed(2));
}

export function linearToDbfs(amplitude: number, floorDb = -96): number {
  if (amplitude <= 1e-9) return floorDb;
  return Number(Math.max(floorDb, 20 * Math.log10(amplitude)).toFixed(2));
}

export function dbfsToLinear(db: number): number {
  return Math.pow(10, db / 20);
}

export function computeRmsDbfs(samples: ArrayLike<number>): number {
  if (!samples.length) return -96;
  let sumSq = 0;
  for (let i = 0; i < samples.length; i++) {
    sumSq += samples[i] * samples[i];
  }
  return linearToDbfs(Math.sqrt(sumSq / samples.length));
}

export function createAudioCleanupClient(baseUrl = '/api/audio-cleanup', fetchImpl: typeof fetch = fetch) {
  const cleanBase = baseUrl.replace(/\/$/, '');

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetchImpl(`${cleanBase}${path}`, {
      headers: { 'Content-Type': 'application/json', ...(init?.headers ?? {}) },
      ...init,
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`audio-cleanup API error (${res.status}): ${text}`);
    }
    return (await res.json()) as T;
  }

  return {
    health: () => request<AudioCleanupHealthStatus>('/health'),
    listProfiles: () => request<Record<string, CleanupConfig>>('/profiles'),
    analyzeNoise: (rmsDbFrames: number[]) =>
      request<NoiseFloorEstimate>('/analyze-noise', {
        method: 'POST',
        body: JSON.stringify({ rms_db_frames: rmsDbFrames }),
      }),
    recommend: (rmsDbFrames: number[], lowLatency = false, sampleRateHz = 48000) =>
      request<CleanupRecommendation>('/recommend', {
        method: 'POST',
        body: JSON.stringify({
          rms_db_frames: rmsDbFrames,
          low_latency: lowLatency,
          sample_rate_hz: sampleRateHz,
        }),
      }),
    planPipeline: (config: CleanupConfig) =>
      request<CleanupPipelinePlan>('/pipeline/plan', {
        method: 'POST',
        body: JSON.stringify(config),
      }),
    analyzePcm: (samples: number[], sampleRateHz = 48000) =>
      request<AudioMetrics>('/analyze-pcm', {
        method: 'POST',
        body: JSON.stringify({ samples, sample_rate_hz: sampleRateHz }),
      }),
    processPcm: (body: PcmProcessRequest) =>
      request<PcmProcessResult>('/process', {
        method: 'POST',
        body: JSON.stringify(body),
      }),
    listJobs: (limit = 50) => request<CleanupJobRecord[]>(`/jobs?limit=${limit}`),
  };
}
