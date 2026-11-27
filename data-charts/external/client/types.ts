export type { PackageMeta } from '../../internal/core';

export type ChartType = 'bar' | 'line' | 'area' | 'scatter' | 'pie';

export interface DataPoint {
  label: string;
  value: number;
  x?: number | null;
}

export interface ChartSeries {
  name: string;
  points: DataPoint[];
}

export interface ChartSpec {
  title: string;
  chart_type: ChartType;
  series: ChartSeries[];
  max_ticks?: number;
}

export interface AxisTick {
  value: number;
  label: string;
  normalized_pos: number;
}

export interface SeriesStats {
  name: string;
  count: number;
  total: number;
  min_val: number;
  max_val: number;
  mean: number;
  median: number;
  std_dev: number;
}

export interface NormalizedPoint {
  label: string;
  value: number;
  norm_x: number;
  norm_y: number;
  share_pct?: number | null;
}

export interface NormalizedSeries {
  name: string;
  points: NormalizedPoint[];
}

export interface ChartRenderPlan {
  title: string;
  chart_type: ChartType;
  y_min: number;
  y_max: number;
  y_ticks: AxisTick[];
  series: NormalizedSeries[];
  stats: SeriesStats[];
}

export interface TicksRequest {
  min_val: number;
  max_val: number;
  max_ticks?: number;
}
