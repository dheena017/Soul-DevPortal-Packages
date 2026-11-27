export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/movie-maker',
  domain: '1. Video & Film',
  layer: 'Layer 2',
  requiresCoopCoep: false,
};
