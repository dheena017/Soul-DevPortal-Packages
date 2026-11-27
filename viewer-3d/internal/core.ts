export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/viewer-3d',
  domain: '4. 3D & Spatial',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
