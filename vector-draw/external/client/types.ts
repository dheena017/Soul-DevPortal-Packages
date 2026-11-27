export type { PackageMeta } from '../../internal/core';

export interface ViewBox {
  min_x: number;
  min_y: number;
  width: number;
  height: number;
}

export interface RectPrimitive {
  kind: 'rect';
  x: number;
  y: number;
  width: number;
  height: number;
  rx?: number;
  fill?: string;
  stroke?: string;
  stroke_width?: number;
}

export interface CirclePrimitive {
  kind: 'circle';
  cx: number;
  cy: number;
  r: number;
  fill?: string;
  stroke?: string;
  stroke_width?: number;
}

export interface PathPrimitive {
  kind: 'path';
  d: string;
  fill?: string;
  stroke?: string;
  stroke_width?: number;
}

export type VectorPrimitive = RectPrimitive | CirclePrimitive | PathPrimitive;

export interface SVGDocumentSpec {
  view_box: ViewBox;
  primitives: VectorPrimitive[];
}

export interface BezierPathRequest {
  points: [number, number][];
  closed?: boolean;
}

export interface BezierPathResponse {
  d: string;
}

export interface SanitizeSVGRequest {
  svg_content: string;
}

export interface SanitizeSVGResult {
  sanitized_svg: string;
  removed_elements: number;
  removed_attributes: number;
}
