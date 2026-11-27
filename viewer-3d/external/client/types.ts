export type { PackageMeta } from '../../internal/core';

export type MeshFormat = 'glb' | 'gltf' | 'obj' | 'usdz' | 'fbx' | 'stl' | 'ply';

export interface FormatCapability {
  format: MeshFormat;
  supports_pbr_materials: boolean;
  supports_animation: boolean;
  supports_draco: boolean;
  web_native: boolean;
  ar_quicklook_compatible: boolean;
}

export interface ConversionRequest {
  source_format: MeshFormat;
  target_format: MeshFormat;
  draco_compress?: boolean;
  embed_textures?: boolean;
}

export interface ConversionPlan {
  source_format: MeshFormat;
  target_format: MeshFormat;
  pipeline_steps: string[];
  lossy_warnings: string[];
  recommended_backend: string;
}

export interface MeshStats {
  triangle_count: number;
  vertex_count: number;
  texture_memory_mb?: number;
}

export interface LODLevel {
  level: number;
  ratio: number;
  target_triangles: number;
  target_vertices: number;
  min_screen_coverage: number;
  estimated_glb_mb: number;
}

export interface LODPlanResult {
  source_triangles: number;
  levels: LODLevel[];
}
