export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/podcast-studio',
  domain: '3. Audio & Music',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
