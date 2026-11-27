export type { PackageMeta } from '../../internal/core';

export type SkeletonFormat = 'canonical' | 'mediapipe' | 'vrm' | 'mixamo';
export type PoseType = 't_pose' | 'a_pose' | 'custom';

export interface RiggingModelSpec {
  id: string;
  name: string;
  joint_count: number;
  supports_3d_mesh_skinning: boolean;
  min_vram_gb: number;
  supported_formats?: string[];
  supports_facial_blendshapes?: boolean;
  supports_hand_tracking?: boolean;
  description?: string;
}

export interface Joint3D {
  name: string;
  x: number;
  y: number;
  z?: number;
  parent?: string | null;
  confidence?: number;
}

export interface BoneSegment {
  name: string;
  parent_joint: string;
  child_joint: string;
  length: number;
  rest_direction: number[];
}

export interface SkeletonValidationRequest {
  joints: Joint3D[];
  symmetry_tolerance?: number;
  min_confidence?: number;
}

export interface SkeletonValidationResult {
  valid: boolean;
  joint_count: number;
  bone_count: number;
  bones: BoneSegment[];
  missing_required_joints: string[];
  symmetry_score: number;
  humanoid_hierarchy_ok: boolean;
  warnings: string[];
}

export interface RetargetRequest {
  joints: Joint3D[];
  source_format?: SkeletonFormat;
  target_format?: SkeletonFormat;
}

export interface RetargetResult {
  source_format: SkeletonFormat;
  target_format: SkeletonFormat;
  mapped_count: number;
  unmapped_joints: string[];
  joints: Joint3D[];
}

export interface SkeletonNormalizeRequest {
  joints: Joint3D[];
  target_height_m?: number;
  center_hips_xz?: boolean;
  ground_lowest_y?: boolean;
}

export interface SkeletonNormalizeResult {
  scale_factor: number;
  original_height_m: number;
  normalized_height_m: number;
  detected_pose: PoseType;
  joints: Joint3D[];
}

export interface RigPreset {
  id: string;
  runtime: 'vrm' | 'rive';
  name: string;
  description: string;
  items: string[];
}

export interface BlenderRigScriptRequest {
  joints: Joint3D[];
  armature_name?: string;
  mesh_name?: string | null;
  auto_weight_paint?: boolean;
  coordinate_scale?: number;
}

export interface BlenderRigScriptResult {
  armature_name: string;
  bone_count: number;
  script: string;
}
