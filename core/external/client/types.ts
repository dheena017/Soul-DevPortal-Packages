export type { PackageMeta } from '../../internal/core';

export interface CapabilityResponse {
  package: string;
  domain: string;
  available_engines: Record<string, boolean>;
  local_models: string[];
  cloud_apis: string[];
}
