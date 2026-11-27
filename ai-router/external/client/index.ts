import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  ProviderHealthMetrics,
  RoutePlanRequest,
  RoutePlanResult,
} from './types';

export type {
  AITaskModality,
  CapabilityResponse,
  PackageMeta,
  ProviderHealthMetrics,
  RoutePlanRequest,
  RoutePlanResult,
  RouteTarget,
  RoutingStrategy,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function planAIRoute(
  req: RoutePlanRequest,
  baseUrl = ''
): Promise<RoutePlanResult> {
  const res = await fetch(`${baseUrl}/api/ai-router/route`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to plan AI route: ${res.status}`);
  return res.json() as Promise<RoutePlanResult>;
}

export async function getRouterMetrics(baseUrl = ''): Promise<ProviderHealthMetrics[]> {
  const res = await fetch(`${baseUrl}/api/ai-router/metrics`);
  if (!res.ok) throw new Error(`Failed to fetch router metrics: ${res.status}`);
  return res.json() as Promise<ProviderHealthMetrics[]>;
}
