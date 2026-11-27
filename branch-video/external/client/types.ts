export type { PackageMeta } from '../../internal/core';

export interface ChoiceOption {
  choice_id: string;
  label: string;
  target_node_id: string;
  required_flag?: string | null;
  set_flag?: string | null;
}

export interface VideoNode {
  node_id: string;
  title: string;
  video_uri: string;
  duration_sec?: number;
  is_terminal?: boolean;
  choices?: ChoiceOption[];
}

export interface BranchGraph {
  graph_id: string;
  start_node_id: string;
  nodes: VideoNode[];
}

export interface BranchValidationReport {
  valid: boolean;
  missing_targets: string[];
  unreachable_nodes: string[];
  dead_end_nodes: string[];
  has_cycle: boolean;
}

export interface PlaybackState {
  current_node_id: string;
  visited_nodes: string[];
  flags: Record<string, boolean>;
  is_ended: boolean;
}
