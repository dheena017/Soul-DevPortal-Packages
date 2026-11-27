export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/shader-graph',
  domain: '11. Game Dev & Physics',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
