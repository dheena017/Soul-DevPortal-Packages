export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/audio-maker',
  domain: '3. Audio & Music',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
