export type { PackageMeta } from '../../internal/core';

export type MeshTargetPlatform = 'web' | 'mobile' | 'desktop';
export type MeshFormat = 'glb' | 'obj' | 'fbx' | 'usdz';
export type Job3DStatus = 'queued' | 'generating' | 'remeshing' | 'completed' | 'failed';

export interface Model3DSpec {
  id: string;
  name: string;
  is_local: boolean;
  supports_pbr_textures: boolean;
  supports_text_to_3d: boolean;
  supports_image_to_3d: boolean;
  default_polycount: number;
  min_vram_gb: number;
  best_for: string;
}

export interface MeshStatsRequest {
  vertices: number;
  faces: number;
  has_uvs?: boolean;
  has_normals?: boolean;
  texture_resolution?: number;
  format?: MeshFormat;
  target_platform?: MeshTargetPlatform;
}

export interface MeshBudgetReport {
  within_budget: boolean;
  target_platform: MeshTargetPlatform;
  max_recommended_faces: number;
  face_count: number;
  estimated_file_mb: number;
  estimated_vram_texture_mb: number;
  recommended_decimation_ratio: number;
  warnings: string[];
}

export interface Generation3DRequest {
  model_id?: string;
  prompt?: string;
  image_url?: string;
  target_polycount?: number;
  output_format?: MeshFormat;
}

export interface Generation3DPlan {
  valid: boolean;
  model_id: string;
  is_local: boolean;
  estimated_vram_gb: number;
  estimated_time_sec: number;
  output_format: MeshFormat;
  enhanced_prompt?: string | null;
  warnings: string[];
}

export interface Recommend3DRequest {
  has_prompt?: boolean;
  has_image?: boolean;
  needs_pbr?: boolean;
  prefer_local?: boolean;
  max_vram_gb?: number;
}

export interface Recommend3DResult {
  recommended_model_id: string;
  reason: string;
  fallback_model_id: string;
}

export interface LODLevelSpec {
  level: string;
  target_faces: number;
  texture_resolution: number;
  draco_compression: boolean;
}

export interface LODPipelinePlan {
  source_faces: number;
  target_platform: MeshTargetPlatform;
  normalize_origin: boolean;
  y_up_axis: boolean;
  levels: LODLevelSpec[];
}

export interface Job3DRecord {
  job_id: string;
  model_id: string;
  status: Job3DStatus;
  prompt?: string | null;
  image_url?: string | null;
  output_format: MeshFormat;
  mesh_url?: string | null;
  face_count?: number | null;
  created_at: string;
}
