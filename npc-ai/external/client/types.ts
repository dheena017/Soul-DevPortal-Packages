export type { PackageMeta } from '../../internal/core';

export type BTNodeKind = 'sequence' | 'selector' | 'inverter' | 'condition' | 'action';
export type BTNodeStatus = 'SUCCESS' | 'FAILURE' | 'RUNNING';
export type CompareOp = 'eq' | 'neq' | 'gt' | 'lt' | 'gte' | 'lte';
export type BlackboardValue = number | boolean | string;

export interface Blackboard {
  values: Record<string, BlackboardValue>;
}

export interface BTNode {
  id: string;
  kind: BTNodeKind;
  key?: string | null;
  expected?: BlackboardValue | null;
  op?: CompareOp;
  set_key?: string | null;
  set_value?: BlackboardValue | null;
  children?: BTNode[];
}

export interface BTTickResult {
  status: BTNodeStatus;
  executed_nodes: string[];
  blackboard: Blackboard;
}

export interface UtilityAction {
  name: string;
  weights: Record<string, number>;
}

export interface BTTickRequest {
  root: BTNode;
  blackboard?: Blackboard;
}

export interface UtilitySelectRequest {
  actions: UtilityAction[];
  blackboard: Blackboard;
}

export interface UtilitySelectResult {
  selected_action: string | null;
  scores: Record<string, number>;
}

export interface NpcAIHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  architectures: string[];
}
