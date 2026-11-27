import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AxisTick,
  ChartRenderPlan,
  ChartSeries,
  ChartSpec,
  SeriesStats,
  TicksRequest,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function computeNiceTicks(
  req: TicksRequest,
  baseUrl = '/api/data-charts'
): Promise<AxisTick[]> {
  const res = await fetch(`${baseUrl}/ticks`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`computeNiceTicks failed: ${res.status}`);
  return res.json() as Promise<AxisTick[]>;
}

export async function buildChartPlan(
  spec: ChartSpec,
  baseUrl = '/api/data-charts'
): Promise<ChartRenderPlan> {
  const res = await fetch(`${baseUrl}/plan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(spec),
  });
  if (!res.ok) throw new Error(`buildChartPlan failed: ${res.status}`);
  return res.json() as Promise<ChartRenderPlan>;
}

export async function computeSeriesStats(
  series: ChartSeries,
  baseUrl = '/api/data-charts'
): Promise<SeriesStats> {
  const res = await fetch(`${baseUrl}/stats`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(series),
  });
  if (!res.ok) throw new Error(`computeSeriesStats failed: ${res.status}`);
  return res.json() as Promise<SeriesStats>;
}
