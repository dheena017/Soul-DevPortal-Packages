import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { JobStatus, RenderJob, RenderJobCreate } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function enqueueRenderJob(
  req: RenderJobCreate,
  baseUrl = '/api/render-queue'
): Promise<RenderJob> {
  const res = await fetch(`${baseUrl}/jobs`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`enqueueRenderJob failed: ${res.status}`);
  return res.json() as Promise<RenderJob>;
}

export async function listRenderJobs(
  status?: JobStatus,
  baseUrl = '/api/render-queue'
): Promise<RenderJob[]> {
  const qs = status ? `?status=${encodeURIComponent(status)}` : '';
  const res = await fetch(`${baseUrl}/jobs${qs}`);
  if (!res.ok) throw new Error(`listRenderJobs failed: ${res.status}`);
  return res.json() as Promise<RenderJob[]>;
}

export async function claimNextRenderJob(
  baseUrl = '/api/render-queue'
): Promise<RenderJob | null> {
  const res = await fetch(`${baseUrl}/jobs/claim`, {
    method: 'POST',
  });
  if (!res.ok) throw new Error(`claimNextRenderJob failed: ${res.status}`);
  return res.json() as Promise<RenderJob | null>;
}

export async function completeRenderJob(
  jobId: string,
  outputUri?: string,
  baseUrl = '/api/render-queue'
): Promise<RenderJob> {
  const res = await fetch(`${baseUrl}/jobs/${encodeURIComponent(jobId)}/complete`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ output_uri: outputUri ?? null }),
  });
  if (!res.ok) throw new Error(`completeRenderJob failed: ${res.status}`);
  return res.json() as Promise<RenderJob>;
}

export async function failRenderJob(
  jobId: string,
  error: string,
  baseUrl = '/api/render-queue'
): Promise<RenderJob> {
  const res = await fetch(`${baseUrl}/jobs/${encodeURIComponent(jobId)}/fail`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ error }),
  });
  if (!res.ok) throw new Error(`failRenderJob failed: ${res.status}`);
  return res.json() as Promise<RenderJob>;
}

export async function cancelRenderJob(
  jobId: string,
  baseUrl = '/api/render-queue'
): Promise<RenderJob> {
  const res = await fetch(`${baseUrl}/jobs/${encodeURIComponent(jobId)}/cancel`, {
    method: 'POST',
  });
  if (!res.ok) throw new Error(`cancelRenderJob failed: ${res.status}`);
  return res.json() as Promise<RenderJob>;
}
