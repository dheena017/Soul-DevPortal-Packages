export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/node-pipelines',
  domain: '9. Studio Workflow & Delivery',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
