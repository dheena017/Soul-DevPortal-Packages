export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/color-luts',
  domain: '1. Video & Film',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
