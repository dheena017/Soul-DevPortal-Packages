import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  ComponentNode,
  FlowGraphResponse,
  PrototypeFlow,
  PrototypeHealthStatus,
  PrototypeValidationReport,
} from './types';

export type {
  ComponentNode,
  FlowGraphResponse,
  IssueSeverity,
  LayoutKind,
  PackageMeta,
  PrototypeFlow,
  PrototypeHealthStatus,
  PrototypeScreen,
  PrototypeValidationReport,
  ScreenTransition,
  ValidationIssue,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function countNodes(root: ComponentNode): number {
  const children = root.children ?? [];
  return 1 + children.reduce((acc, child) => acc + countNodes(child), 0);
}

export function findNodeById(root: ComponentNode, id: string): ComponentNode | null {
  if (root.id === id) return root;
  for (const child of root.children ?? []) {
    const match = findNodeById(child, id);
    if (match) return match;
  }
  return null;
}

export async function fetchPrototypeHealth(baseUrl = ''): Promise<PrototypeHealthStatus> {
  const res = await fetch(`${baseUrl}/api/ui-prototype/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<PrototypeHealthStatus>;
}

export async function validatePrototypeFlow(
  flow: PrototypeFlow,
  baseUrl = '',
): Promise<PrototypeValidationReport> {
  const res = await fetch(`${baseUrl}/api/ui-prototype/validate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(flow),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<PrototypeValidationReport>;
}

export async function fetchFlowGraph(
  flow: PrototypeFlow,
  baseUrl = '',
): Promise<FlowGraphResponse> {
  const res = await fetch(`${baseUrl}/api/ui-prototype/flow-graph`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(flow),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<FlowGraphResponse>;
}
