export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/ai-agents',
  domain: '0. Core AI Orchestration',
  layer: 'Layer 1',
  requiresCoopCoep: false,
};
