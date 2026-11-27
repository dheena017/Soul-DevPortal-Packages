export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/media-info',
  domain: '5. Publishing, Live & Management',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
