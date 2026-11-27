export type { PackageMeta } from '../../internal/core';

export type LayoutKind = 'stack' | 'grid' | 'flex';
export type IssueSeverity = 'error' | 'warning';

export interface ComponentNode {
  id: string;
  component_type: string;
  layout?: LayoutKind;
  props?: Record<string, unknown>;
  on_click_target?: string | null;
  children?: ComponentNode[];
}

export interface ScreenTransition {
  from_screen: string;
  to_screen: string;
  trigger_node_id: string;
  action?: 'push' | 'replace' | 'modal';
}

export interface PrototypeScreen {
  id: string;
  name: string;
  route: string;
  viewport_width?: number;
  viewport_height?: number;
  root: ComponentNode;
}

export interface PrototypeFlow {
  id: string;
  name: string;
  entry_screen_id: string;
  screens: PrototypeScreen[];
  transitions?: ScreenTransition[];
}

export interface ValidationIssue {
  severity: IssueSeverity;
  node_id: string;
  message: string;
}

export interface PrototypeValidationReport {
  valid: boolean;
  screen_count: number;
  node_count: number;
  issues: ValidationIssue[];
}

export interface FlowGraphResponse {
  flow_id: string;
  entry_screen_id: string;
  adjacency: Record<string, string[]>;
}

export interface PrototypeHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
}
