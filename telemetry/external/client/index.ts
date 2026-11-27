import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  MetricSample,
  MetricSummary,
  SpanRecord,
  TelemetryHealthStatus,
  TraceSummary,
} from './types';

export type {
  MetricSample,
  MetricSummary,
  PackageMeta,
  SpanRecord,
  SpanStatus,
  TelemetryHealthStatus,
  TraceSummary,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function computeSpanDurationMs(span: SpanRecord): number {
  return Math.max(0, span.end_ms - span.start_ms);
}

export function isErrorSpan(span: SpanRecord): boolean {
  return span.status === 'error';
}

export async function fetchTelemetryHealth(baseUrl = ''): Promise<TelemetryHealthStatus> {
  const res = await fetch(`${baseUrl}/api/telemetry/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<TelemetryHealthStatus>;
}

export async function summarizeMetrics(
  samples: MetricSample[],
  baseUrl = '',
): Promise<MetricSummary[]> {
  const res = await fetch(`${baseUrl}/api/telemetry/metrics/summarize`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(samples),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<MetricSummary[]>;
}

export async function summarizeTraces(
  spans: SpanRecord[],
  baseUrl = '',
): Promise<TraceSummary[]> {
  const res = await fetch(`${baseUrl}/api/telemetry/traces/summarize`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(spans),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<TraceSummary[]>;
}
