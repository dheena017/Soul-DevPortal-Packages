export type { PackageMeta } from '../../internal/core';

export type JobStatus = 'queued' | 'running' | 'completed' | 'failed' | 'cancelled';

export interface RenderJobCreate {
  project_id: string;
  preset?: string;
  priority?: number;
  max_retries?: number;
  payload?: Record<string, unknown>;
}

export interface RenderJob {
  job_id: string;
  project_id: string;
  preset: string;
  priority: number;
  status: JobStatus;
  attempts: number;
  max_retries: number;
  payload: Record<string, unknown>;
  output_uri: string | null;
  last_error: string | null;
  created_at: string;
  updated_at: string;
}
