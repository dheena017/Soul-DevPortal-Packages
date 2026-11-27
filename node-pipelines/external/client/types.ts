export type { PackageMeta } from '../../internal/core';

export interface PipelineNode {
  node_id: string;
  kind: string;
  params?: Record<string, unknown>;
}

export interface PipelineEdge {
  source_node_id: string;
  target_node_id: string;
  source_port?: string;
  target_port?: string;
}

export interface PipelineGraph {
  pipeline_id: string;
  nodes: PipelineNode[];
  edges: PipelineEdge[];
}

export interface ValidationResult {
  valid: boolean;
  has_cycle: boolean;
  topological_order: string[];
  cycle_nodes: string[];
  missing_node_refs: string[];
}

export interface ExecutionStage {
  stage_index: number;
  node_ids: string[];
}

export interface ExecutionPlan {
  pipeline_id: string;
  total_nodes: number;
  total_stages: number;
  topological_order: string[];
  stages: ExecutionStage[];
}
