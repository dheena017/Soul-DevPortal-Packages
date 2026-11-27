export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/audit-logs',
  domain: '12. Security & Metering',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
