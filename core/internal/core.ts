export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/core',
  domain: '0. Core Foundation',
  layer: 'Layer 0',
  requiresCoopCoep: true,
};
