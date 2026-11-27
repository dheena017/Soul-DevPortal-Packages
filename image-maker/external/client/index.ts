import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { CanvasComposition, ComfyWorkflowSpec, GenerationPrompt } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function alignToMultipleOf8(value: number): number {
  return Math.max(8, Math.round(value / 8) * 8);
}

export async function buildComfyWorkflow(
  prompt: GenerationPrompt,
  baseUrl = '',
): Promise<ComfyWorkflowSpec> {
  const res = await fetch(`${baseUrl}/api/image-maker/comfy-workflow`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(prompt),
  });
  if (!res.ok) throw new Error(`image-maker comfy-workflow failed (${res.status})`);
  return (await res.json()) as ComfyWorkflowSpec;
}

export async function composeSvg(
  comp: CanvasComposition,
  baseUrl = '',
): Promise<string> {
  const res = await fetch(`${baseUrl}/api/image-maker/compose-svg`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(comp),
  });
  if (!res.ok) throw new Error(`image-maker compose-svg failed (${res.status})`);
  return await res.text();
}
