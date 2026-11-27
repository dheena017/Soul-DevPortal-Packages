export type { PackageMeta } from '../../internal/core';

export type SpanStatus = 'ok' | 'error';

export interface MetricSample {
  name: string;
  value: number;
  timestamp_ms?: number;
  tags?: Record<string, string>;
}

export interface SpanRecord {
  trace_id: string;
  span_id: string;
  parent_span_id?: string | null;
  name: string;
  start_ms: number;
  end_ms: number;
  status?: SpanStatus;
}

export interface MetricSummary {
  name: string;
  count: number;
  min_val: number;
  max_val: number;
  mean_val: number;
  p50_val: number;
  p95_val: number;
}

export interface TraceSummary {
  trace_id: string;
  span_count: number;
  total_duration_ms: number;
  error_count: number;
  root_spans: string[];
}

export interface TelemetryHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  otlp_compatible: boolean;
}
