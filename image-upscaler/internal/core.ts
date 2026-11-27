export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/image-upscaler',
  domain: '2. Image & Design',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
