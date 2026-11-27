import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  BatchJobRecord,
  BatchRenderHealthStatus,
  BatchRenderJobRequest,
  BatchRenderPlan,
  CsvBatchRequest,
  RenderPreset,
  TaskStatusUpdateRequest,
} from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function formatDuration(seconds: number): string {
  if (seconds < 60) return `${seconds.toFixed(1)}s`;
  const mins = Math.floor(seconds / 60);
  const rem = Math.round(seconds % 60);
  return `${mins}m ${rem}s`;
}

export async function getBatchRenderHealth(baseUrl = ''): Promise<BatchRenderHealthStatus> {
  const res = await fetch(`${baseUrl}/api/batch-render/health`);
  if (!res.ok) throw new Error(`Failed to fetch batch-render health: ${res.status}`);
  return res.json() as Promise<BatchRenderHealthStatus>;
}

export async function listRenderPresets(baseUrl = ''): Promise<RenderPreset[]> {
  const res = await fetch(`${baseUrl}/api/batch-render/presets`);
  if (!res.ok) throw new Error(`Failed to list presets: ${res.status}`);
  return res.json() as Promise<RenderPreset[]>;
}

export async function registerRenderPreset(
  preset: RenderPreset,
  baseUrl = ''
): Promise<RenderPreset> {
  const res = await fetch(`${baseUrl}/api/batch-render/presets`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(preset),
  });
  if (!res.ok) throw new Error(`Failed to register preset: ${res.status}`);
  return res.json() as Promise<RenderPreset>;
}

export async function parseBatchCsv(
  req: CsvBatchRequest,
  baseUrl = ''
): Promise<BatchRenderJobRequest> {
  const res = await fetch(`${baseUrl}/api/batch-render/parse-csv`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to parse batch CSV: ${res.status}`);
  return res.json() as Promise<BatchRenderJobRequest>;
}

export async function planBatchRender(
  req: BatchRenderJobRequest,
  baseUrl = '',
): Promise<BatchRenderPlan> {
  const res = await fetch(`${baseUrl}/api/batch-render/plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to plan batch render: ${res.status}`);
  return res.json() as Promise<BatchRenderPlan>;
}

export async function enqueueBatchJob(
  req: BatchRenderJobRequest,
  baseUrl = ''
): Promise<BatchJobRecord> {
  const res = await fetch(`${baseUrl}/api/batch-render/jobs`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to enqueue batch job: ${res.status}`);
  return res.json() as Promise<BatchJobRecord>;
}

export async function enqueueBatchJobFromCsv(
  req: CsvBatchRequest,
  baseUrl = ''
): Promise<BatchJobRecord> {
  const res = await fetch(`${baseUrl}/api/batch-render/jobs/from-csv`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to enqueue batch job from CSV: ${res.status}`);
  return res.json() as Promise<BatchJobRecord>;
}

export async function listBatchJobs(limit = 50, baseUrl = ''): Promise<BatchJobRecord[]> {
  const res = await fetch(`${baseUrl}/api/batch-render/jobs?limit=${limit}`);
  if (!res.ok) throw new Error(`Failed to list batch jobs: ${res.status}`);
  return res.json() as Promise<BatchJobRecord[]>;
}

export async function getBatchJob(jobId: string, baseUrl = ''): Promise<BatchJobRecord> {
  const res = await fetch(`${baseUrl}/api/batch-render/jobs/${encodeURIComponent(jobId)}`);
  if (!res.ok) throw new Error(`Failed to get batch job: ${res.status}`);
  return res.json() as Promise<BatchJobRecord>;
}

export async function updateBatchTaskStatus(
  jobId: string,
  taskId: string,
  body: TaskStatusUpdateRequest,
  baseUrl = ''
): Promise<BatchJobRecord> {
  const res = await fetch(
    `${baseUrl}/api/batch-render/jobs/${encodeURIComponent(jobId)}/tasks/${encodeURIComponent(taskId)}`,
    {
      method: 'PATCH',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    }
  );
  if (!res.ok) throw new Error(`Failed to update batch task status: ${res.status}`);
  return res.json() as Promise<BatchJobRecord>;
}

export async function cancelBatchJob(jobId: string, baseUrl = ''): Promise<BatchJobRecord> {
  const res = await fetch(`${baseUrl}/api/batch-render/jobs/${encodeURIComponent(jobId)}/cancel`, {
    method: 'POST',
  });
  if (!res.ok) throw new Error(`Failed to cancel batch job: ${res.status}`);
  return res.json() as Promise<BatchJobRecord>;
}

export async function retryBatchJob(jobId: string, baseUrl = ''): Promise<BatchJobRecord> {
  const res = await fetch(`${baseUrl}/api/batch-render/jobs/${encodeURIComponent(jobId)}/retry`, {
    method: 'POST',
  });
  if (!res.ok) throw new Error(`Failed to retry batch job: ${res.status}`);
  return res.json() as Promise<BatchJobRecord>;
}

export function createBatchRenderClient(baseUrl = '/api/batch-render', fetchImpl: typeof fetch = fetch) {
  const cleanBase = baseUrl.replace(/\/$/, '');

  async function request<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await fetchImpl(`${cleanBase}${path}`, {
      headers: { 'Content-Type': 'application/json', ...(init?.headers ?? {}) },
      ...init,
    });
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`batch-render API error (${res.status}): ${text}`);
    }
    return (await res.json()) as T;
  }

  return {
    health: () => request<BatchRenderHealthStatus>('/health'),
    listPresets: () => request<RenderPreset[]>('/presets'),
    registerPreset: (preset: RenderPreset) =>
      request<RenderPreset>('/presets', { method: 'POST', body: JSON.stringify(preset) }),
    parseCsv: (body: CsvBatchRequest) =>
      request<BatchRenderJobRequest>('/parse-csv', { method: 'POST', body: JSON.stringify(body) }),
    plan: (body: BatchRenderJobRequest) =>
      request<BatchRenderPlan>('/plan', { method: 'POST', body: JSON.stringify(body) }),
    enqueueJob: (body: BatchRenderJobRequest) =>
      request<BatchJobRecord>('/jobs', { method: 'POST', body: JSON.stringify(body) }),
    enqueueFromCsv: (body: CsvBatchRequest) =>
      request<BatchJobRecord>('/jobs/from-csv', { method: 'POST', body: JSON.stringify(body) }),
    listJobs: (limit = 50) => request<BatchJobRecord[]>(`/jobs?limit=${limit}`),
    getJob: (jobId: string) => request<BatchJobRecord>(`/jobs/${encodeURIComponent(jobId)}`),
    updateTaskStatus: (jobId: string, taskId: string, body: TaskStatusUpdateRequest) =>
      request<BatchJobRecord>(
        `/jobs/${encodeURIComponent(jobId)}/tasks/${encodeURIComponent(taskId)}`,
        { method: 'PATCH', body: JSON.stringify(body) },
      ),
    cancelJob: (jobId: string) =>
      request<BatchJobRecord>(`/jobs/${encodeURIComponent(jobId)}/cancel`, { method: 'POST' }),
    retryJob: (jobId: string) =>
      request<BatchJobRecord>(`/jobs/${encodeURIComponent(jobId)}/retry`, { method: 'POST' }),
  };
}
