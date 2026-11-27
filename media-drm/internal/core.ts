export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/media-drm',
  domain: '12. Security & Metering',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
