export type { PackageMeta } from '../../internal/core';

export type AITaskModality = 'llm' | 'image' | 'video' | 'audio' | '3d' | 'avatar' | 'asr';
export type RoutingStrategy = 'cost_optimized' | 'quality_first' | 'local_first' | 'low_latency';

export interface CapabilityResponse {
  package: string;
  domain: string;
  available_engines: Record<string, boolean>;
  local_models: string[];
  cloud_apis: string[];
}

export interface RoutePlanRequest {
  modality: AITaskModality;
  strategy?: RoutingStrategy;
  max_vram_gb?: number;
  allow_cloud?: boolean;
}

export interface RouteTarget {
  target: string;
  provider: string;
  model_id: string;
  estimated_cost_usd: number;
}

export interface RoutePlanResult {
  modality: AITaskModality;
  strategy: RoutingStrategy;
  primary: RouteTarget;
  fallbacks: RouteTarget[];
  reason: string;
}

export interface ProviderHealthMetrics {
  provider: string;
  total_calls: number;
  failures: number;
  consecutive_failures: number;
  circuit_open: boolean;
  avg_latency_ms: number;
}
