import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  Generation3DPlan,
  Generation3DRequest,
  Job3DRecord,
  LODPipelinePlan,
  MeshBudgetReport,
  MeshStatsRequest,
  MeshTargetPlatform,
  Model3DSpec,
  Recommend3DRequest,
  Recommend3DResult,
} from './types';

export type {
  Generation3DPlan,
  Generation3DRequest,
  Job3DRecord,
  Job3DStatus,
  LODLevelSpec,
  LODPipelinePlan,
  MeshBudgetReport,
  MeshFormat,
  MeshStatsRequest,
  MeshTargetPlatform,
  Model3DSpec,
  PackageMeta,
  Recommend3DRequest,
  Recommend3DResult,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function list3DModels(baseUrl = ''): Promise<Model3DSpec[]> {
  const res = await fetch(`${baseUrl}/api/ai-3d/models`);
  if (!res.ok) throw new Error(`Failed to list 3D models: ${res.status}`);
  return res.json() as Promise<Model3DSpec[]>;
}

export async function recommend3DModel(
  req: Recommend3DRequest,
  baseUrl = ''
): Promise<Recommend3DResult> {
  const res = await fetch(`${baseUrl}/api/ai-3d/recommend`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to recommend 3D model: ${res.status}`);
  return res.json() as Promise<Recommend3DResult>;
}

export async function analyzeMeshBudget(
  req: MeshStatsRequest,
  baseUrl = ''
): Promise<MeshBudgetReport> {
  const res = await fetch(`${baseUrl}/api/ai-3d/analyze-mesh`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to analyze mesh: ${res.status}`);
  return res.json() as Promise<MeshBudgetReport>;
}

export async function validateGeneration3D(
  req: Generation3DRequest,
  baseUrl = ''
): Promise<Generation3DPlan> {
  const res = await fetch(`${baseUrl}/api/ai-3d/validate-generation`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to validate 3D generation: ${res.status}`);
  return res.json() as Promise<Generation3DPlan>;
}

export async function planLODPipeline(
  sourceFaces: number,
  platform: MeshTargetPlatform = 'web',
  baseUrl = ''
): Promise<LODPipelinePlan> {
  const res = await fetch(
    `${baseUrl}/api/ai-3d/lod-plan?source_faces=${sourceFaces}&platform=${platform}`
  );
  if (!res.ok) throw new Error(`Failed to plan LOD pipeline: ${res.status}`);
  return res.json() as Promise<LODPipelinePlan>;
}

export async function create3DJob(
  req: Generation3DRequest,
  baseUrl = ''
): Promise<Job3DRecord> {
  const res = await fetch(`${baseUrl}/api/ai-3d/jobs`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to create 3D job: ${res.status}`);
  return res.json() as Promise<Job3DRecord>;
}

export async function list3DJobs(baseUrl = ''): Promise<Job3DRecord[]> {
  const res = await fetch(`${baseUrl}/api/ai-3d/jobs`);
  if (!res.ok) throw new Error(`Failed to list 3D jobs: ${res.status}`);
  return res.json() as Promise<Job3DRecord[]>;
}
