import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  BlenderRigScriptRequest,
  BlenderRigScriptResult,
  RetargetRequest,
  RetargetResult,
  RiggingModelSpec,
  RigPreset,
  SkeletonNormalizeRequest,
  SkeletonNormalizeResult,
  SkeletonValidationRequest,
  SkeletonValidationResult,
} from './types';

export type {
  BlenderRigScriptRequest,
  BlenderRigScriptResult,
  BoneSegment,
  Joint3D,
  PackageMeta,
  PoseType,
  RetargetRequest,
  RetargetResult,
  RiggingModelSpec,
  RigPreset,
  SkeletonFormat,
  SkeletonNormalizeRequest,
  SkeletonNormalizeResult,
  SkeletonValidationRequest,
  SkeletonValidationResult,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function listRiggingModels(baseUrl = ''): Promise<RiggingModelSpec[]> {
  const res = await fetch(`${baseUrl}/api/ai-rigging/models`);
  if (!res.ok) throw new Error(`Failed to list rigging models: ${res.status}`);
  return res.json() as Promise<RiggingModelSpec[]>;
}

export async function getHumanoidTopology(
  baseUrl = ''
): Promise<Record<string, string | null>> {
  const res = await fetch(`${baseUrl}/api/ai-rigging/topology`);
  if (!res.ok) throw new Error(`Failed to fetch topology: ${res.status}`);
  return res.json() as Promise<Record<string, string | null>>;
}

export async function getSkeletonMappings(
  baseUrl = ''
): Promise<Record<string, Record<string, string>>> {
  const res = await fetch(`${baseUrl}/api/ai-rigging/mappings`);
  if (!res.ok) throw new Error(`Failed to fetch skeleton mappings: ${res.status}`);
  return res.json() as Promise<Record<string, Record<string, string>>>;
}

export async function listRigPresets(baseUrl = ''): Promise<RigPreset[]> {
  const res = await fetch(`${baseUrl}/api/ai-rigging/presets`);
  if (!res.ok) throw new Error(`Failed to list rig presets: ${res.status}`);
  return res.json() as Promise<RigPreset[]>;
}

export async function validateRigSkeleton(
  req: SkeletonValidationRequest,
  baseUrl = ''
): Promise<SkeletonValidationResult> {
  const res = await fetch(`${baseUrl}/api/ai-rigging/validate-skeleton`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to validate skeleton: ${res.status}`);
  return res.json() as Promise<SkeletonValidationResult>;
}

export async function retargetRigSkeleton(
  req: RetargetRequest,
  baseUrl = ''
): Promise<RetargetResult> {
  const res = await fetch(`${baseUrl}/api/ai-rigging/retarget`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to retarget skeleton: ${res.status}`);
  return res.json() as Promise<RetargetResult>;
}

export async function normalizeRigSkeleton(
  req: SkeletonNormalizeRequest,
  baseUrl = ''
): Promise<SkeletonNormalizeResult> {
  const res = await fetch(`${baseUrl}/api/ai-rigging/normalize`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to normalize skeleton: ${res.status}`);
  return res.json() as Promise<SkeletonNormalizeResult>;
}

export async function generateBlenderRigScript(
  req: BlenderRigScriptRequest,
  baseUrl = ''
): Promise<BlenderRigScriptResult> {
  const res = await fetch(`${baseUrl}/api/ai-rigging/blender-script`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to generate Blender rig script: ${res.status}`);
  return res.json() as Promise<BlenderRigScriptResult>;
}
