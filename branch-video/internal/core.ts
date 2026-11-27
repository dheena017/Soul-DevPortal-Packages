export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/branch-video',
  domain: '8. Spatial, Interactive & Data Media',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
