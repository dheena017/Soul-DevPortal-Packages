import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { BranchGraph, BranchValidationReport, PlaybackState } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function validateBranchGraph(
  graph: BranchGraph,
  baseUrl = '/api/branch-video'
): Promise<BranchValidationReport> {
  const res = await fetch(`${baseUrl}/validate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(graph),
  });
  if (!res.ok) throw new Error(`validateBranchGraph failed: ${res.status}`);
  return res.json() as Promise<BranchValidationReport>;
}

export async function advancePlayback(
  graph: BranchGraph,
  state: PlaybackState,
  choiceId: string,
  baseUrl = '/api/branch-video'
): Promise<PlaybackState> {
  const res = await fetch(`${baseUrl}/advance`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ graph, state, choice_id: choiceId }),
  });
  if (!res.ok) throw new Error(`advancePlayback failed: ${res.status}`);
  return res.json() as Promise<PlaybackState>;
}

export async function findPathsToEndings(
  graph: BranchGraph,
  baseUrl = '/api/branch-video'
): Promise<string[][]> {
  const res = await fetch(`${baseUrl}/paths`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(graph),
  });
  if (!res.ok) throw new Error(`findPathsToEndings failed: ${res.status}`);
  return res.json() as Promise<string[][]>;
}
