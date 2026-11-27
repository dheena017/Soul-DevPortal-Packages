export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/a11y-audit',
  domain: '10. Design Systems & UI',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
