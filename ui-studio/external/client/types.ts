export type { PackageMeta } from '../../internal/core';

export type ElementKind = 'frame' | 'text' | 'rect' | 'button' | 'image';
export type AlignMode = 'left' | 'center' | 'right' | 'top';

export interface CanvasElement {
  id: string;
  kind: ElementKind;
  x: number;
  y: number;
  width: number;
  height: number;
  z_index?: number;
  styles?: Record<string, string>;
}

export interface BoundingBox {
  x: number;
  y: number;
  width: number;
  height: number;
}

export interface OverlapReport {
  overlapping_pairs: [string, string][];
  bounding_box: BoundingBox;
}

export interface SnapRequest {
  elements: CanvasElement[];
  grid_size?: number;
}

export interface AlignRequest {
  elements: CanvasElement[];
  mode?: AlignMode;
}

export interface StudioHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
}
