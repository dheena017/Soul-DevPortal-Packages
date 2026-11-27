export interface PackageMeta {
  name: string;
  domain: string;
  layer: string;
  requiresCoopCoep: boolean;
}

export interface BrowserRuntimeProbe {
  webgpu: boolean;
  wasm: boolean;
  hardwareConcurrency: number;
  recommendedBrowserBackend: 'webgpu' | 'wasm' | 'none';
}

export const PACKAGE_META: PackageMeta = {
  name: '@workspace/ai-local',
  domain: '0. Core AI Orchestration',
  layer: 'Layer 1',
  requiresCoopCoep: false,
};

/**
 * Safely inspect browser WebGPU/WASM capabilities for @huggingface/transformers.
 * Works safely in both browser and SSR/Node environments.
 */
export function probeBrowserRuntime(): BrowserRuntimeProbe {
  const nav = typeof navigator !== 'undefined' ? (navigator as Navigator & { gpu?: unknown }) : undefined;
  const webgpu = Boolean(nav && 'gpu' in nav && nav.gpu);
  const wasm = typeof WebAssembly !== 'undefined';
  const hardwareConcurrency = nav?.hardwareConcurrency ?? 1;

  let recommendedBrowserBackend: BrowserRuntimeProbe['recommendedBrowserBackend'] = 'none';
  if (webgpu) {
    recommendedBrowserBackend = 'webgpu';
  } else if (wasm) {
    recommendedBrowserBackend = 'wasm';
  }

  return {
    webgpu,
    wasm,
    hardwareConcurrency,
    recommendedBrowserBackend,
  };
}
