export type { PackageMeta } from '../../internal/core';

export type EasingType = 'linear' | 'ease_in' | 'ease_out' | 'ease_in_out' | 'cubic_bezier';
export type PropValue = number | number[];

export interface CubicBezier {
  p1x: number;
  p1y: number;
  p2x: number;
  p2y: number;
}

export interface Keyframe {
  time_sec: number;
  value: PropValue;
  easing?: EasingType;
  bezier?: CubicBezier | null;
}

export interface AnimatedProperty {
  name: string;
  keyframes: Keyframe[];
}

export interface MotionLayer {
  id: string;
  name?: string;
  duration_sec: number;
  properties: AnimatedProperty[];
}

export interface LottieSummary {
  valid: boolean;
  version: string;
  width: number;
  height: number;
  fps: number;
  duration_sec: number;
  layer_count: number;
  errors: string[];
  warnings: string[];
}

export interface EvaluateRequest {
  property: AnimatedProperty;
  time_sec: number;
}

export interface EvaluateResponse {
  name: string;
  time_sec: number;
  value: PropValue;
}

export interface SampleLayerRequest {
  layer: MotionLayer;
  fps?: number;
}

export interface SampledFrame {
  frame: number;
  time_sec: number;
  values: Record<string, PropValue>;
}

export interface LottieValidationRequest {
  payload: Record<string, unknown>;
}
