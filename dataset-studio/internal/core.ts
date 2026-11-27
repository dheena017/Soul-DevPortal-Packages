export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/dataset-studio',
  domain: '13. Testing, Evals & Telemetry',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
