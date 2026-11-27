export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/mockups-tryon',
  domain: '7. Brand, Marketing & E-Commerce',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
