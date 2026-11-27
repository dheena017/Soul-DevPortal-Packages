export type { PackageMeta } from '../../internal/core';

export type ExportTarget = 'react-tsx' | 'html-css' | 'vue-sfc';

export interface UINode {
  tag: string;
  id?: string | null;
  class_names?: string[];
  text?: string | null;
  props?: Record<string, string>;
  children?: UINode[];
}

export interface ExportRequest {
  component_name: string;
  target: ExportTarget;
  root: UINode;
  include_styles?: boolean;
}

export interface ExportedArtifact {
  component_name: string;
  target: ExportTarget;
  file_extension: string;
  code: string;
  line_count: number;
}

export interface ExportHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  targets: ExportTarget[];
}
