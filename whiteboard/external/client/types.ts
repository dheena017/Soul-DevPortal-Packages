export type { PackageMeta } from '../../internal/core';

export type NodeShape = 'rectangle' | 'rounded' | 'diamond' | 'circle';
export type FlowDirection = 'TD' | 'LR' | 'BT' | 'RL';

export interface GraphNode {
  id: string;
  label: string;
  x?: number;
  y?: number;
  width?: number;
  height?: number;
  shape?: NodeShape;
  metadata?: Record<string, unknown>;
}

export interface GraphEdge {
  id: string;
  source: string;
  target: string;
  label?: string;
  directed?: boolean;
}

export interface WhiteboardGraph {
  id: string;
  title: string;
  nodes: GraphNode[];
  edges: GraphEdge[];
}

export interface GraphValidationResult {
  valid: boolean;
  has_cycle: boolean;
  cycle_nodes: string[];
  orphan_node_ids: string[];
  dangling_edge_ids: string[];
  errors: string[];
}

export interface MermaidExportRequest {
  graph: WhiteboardGraph;
  direction?: FlowDirection;
}

export interface MermaidExportResponse {
  mermaid: string;
  node_count: number;
  edge_count: number;
}
