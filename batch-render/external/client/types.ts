export type { PackageMeta } from '../../internal/core';

export type TaskStatus = 'pending' | 'running' | 'completed' | 'failed' | 'cancelled';

export interface RenderPreset {
  name: string;
  width: number;
  height: number;
  fps: number;
  bitrate_kbps: number;
  format: string;
  codec?: string;
}

export interface BatchRenderItem {
  id: string;
  source_path: string;
  duration_sec?: number;
  variables?: Record<string, string>;
  presets?: string[];
}

export interface BatchRenderJobRequest {
  job_name: string;
  items: BatchRenderItem[];
  concurrency?: number;
  output_dir?: string;
  composition_id?: string | null;
}

export interface CsvBatchRequest {
  job_name: string;
  csv_text: string;
  default_presets?: string[];
  concurrency?: number;
  output_dir?: string;
  composition_id?: string | null;
}

export interface RenderTask {
  task_id: string;
  item_id: string;
  preset_name: string;
  output_path: string;
  resolved_variables: Record<string, string>;
  ffmpeg_args: string[];
  remotion_args?: string[];
  estimated_duration_sec: number;
  status?: TaskStatus;
  error_message?: string | null;
}

export interface BatchRenderPlan {
  job_name: string;
  total_tasks: number;
  deduped_count: number;
  concurrency: number;
  estimated_wall_clock_sec: number;
  tasks: RenderTask[];
}

export interface BatchJobRecord {
  job_id: string;
  job_name: string;
  status: TaskStatus;
  total_tasks: number;
  completed_tasks: number;
  failed_tasks: number;
  deduped_count: number;
  concurrency: number;
  progress_pct: number;
  estimated_wall_clock_sec: number;
  created_at: string;
  updated_at: string;
  tasks: RenderTask[];
}

export interface TaskStatusUpdateRequest {
  status: TaskStatus;
  error_message?: string | null;
}

export interface BatchRenderHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  storage: string;
}
