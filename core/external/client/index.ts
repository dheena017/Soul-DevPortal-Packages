import { PACKAGE_META, type PackageMeta } from '../../internal/core';
export { ffmpegWasmViteConfig, type FfmpegWasmViteOptions } from '../../internal/vite_wasm';
export type { CapabilityResponse, PackageMeta } from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function fetchHealth(baseUrl = ''): Promise<import('./types').CapabilityResponse> {
  const res = await fetch(`${baseUrl}/api/core/health`);
  if (!res.ok) {
    throw new Error(`core health check failed (${res.status})`);
  }
  return (await res.json()) as import('./types').CapabilityResponse;
}
