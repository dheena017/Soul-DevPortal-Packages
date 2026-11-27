export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/text-video-edit',
  domain: '6. Generative AI & Avatars',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
