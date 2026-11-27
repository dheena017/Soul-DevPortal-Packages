import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { ExecutionPlan, PipelineGraph, ValidationResult } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function validatePipeline(
  graph: PipelineGraph,
  baseUrl = '/api/node-pipelines'
): Promise<ValidationResult> {
  const res = await fetch(`${baseUrl}/validate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(graph),
  });
  if (!res.ok) throw new Error(`validatePipeline failed: ${res.status}`);
  return res.json() as Promise<ValidationResult>;
}

export async function buildExecutionPlan(
  graph: PipelineGraph,
  baseUrl = '/api/node-pipelines'
): Promise<ExecutionPlan> {
  const res = await fetch(`${baseUrl}/plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(graph),
  });
  if (!res.ok) throw new Error(`buildExecutionPlan failed: ${res.status}`);
  return res.json() as Promise<ExecutionPlan>;
}
