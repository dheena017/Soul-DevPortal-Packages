import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  GraphValidationResult,
  MermaidExportRequest,
  MermaidExportResponse,
  WhiteboardGraph,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function countOrphanNodes(graph: WhiteboardGraph): number {
  if (graph.nodes.length <= 1) return 0;
  const connected = new Set<string>();
  for (const edge of graph.edges) {
    connected.add(edge.source);
    connected.add(edge.target);
  }
  return graph.nodes.filter((n) => !connected.has(n.id)).length;
}

export async function validateGraph(
  graph: WhiteboardGraph,
  baseUrl = '',
): Promise<GraphValidationResult> {
  const res = await fetch(`${baseUrl}/api/whiteboard/validate`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(graph),
  });
  if (!res.ok) throw new Error(`whiteboard validate failed (${res.status})`);
  return (await res.json()) as GraphValidationResult;
}

export async function exportMermaid(
  req: MermaidExportRequest,
  baseUrl = '',
): Promise<MermaidExportResponse> {
  const res = await fetch(`${baseUrl}/api/whiteboard/export-mermaid`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`whiteboard export-mermaid failed (${res.status})`);
  return (await res.json()) as MermaidExportResponse;
}
