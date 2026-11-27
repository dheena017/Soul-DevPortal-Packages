import {
  PACKAGE_META,
  probeBrowserRuntime,
  type BrowserRuntimeProbe,
  type PackageMeta,
} from '../../internal/core';
import type {
  BackendType,
  CapabilityResponse,
  InferenceRequest,
  InferenceResponse,
  InferenceStats,
  LoadModelResponse,
  ModelRegistryEntry,
  ModelSpec,
  ModelTask,
  RuntimeProbeResponse,
  VramFitRequest,
  VramFitResult,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export { probeBrowserRuntime };
export type { BrowserRuntimeProbe };

export interface AiLocalClientOptions {
  baseUrl?: string;
  fetcher?: typeof fetch;
}

/**
 * Typed HTTP client for the @workspace/ai-local FastAPI router (/api/ai-local).
 */
export class AiLocalClient {
  private readonly baseUrl: string;
  private readonly fetcher: typeof fetch;

  constructor(options: AiLocalClientOptions = {}) {
    this.baseUrl = (options.baseUrl ?? '/api/ai-local').replace(/\/$/, '');
    this.fetcher = options.fetcher ?? fetch;
  }

  private async request<T>(path: string, init?: RequestInit): Promise<T> {
    const res = await this.fetcher(`${this.baseUrl}${path}`, {
      ...init,
      headers: {
        'Content-Type': 'application/json',
        ...(init?.headers ?? {}),
      },
    });
    if (!res.ok) {
      const detail = await res.text().catch(() => res.statusText);
      throw new Error(`ai-local request failed (${res.status}): ${detail}`);
    }
    return (await res.json()) as T;
  }

  health(): Promise<CapabilityResponse> {
    return this.request<CapabilityResponse>('/health');
  }

  runtime(): Promise<RuntimeProbeResponse> {
    return this.request<RuntimeProbeResponse>('/runtime');
  }

  listModels(filters?: { task?: ModelTask; backend?: BackendType }): Promise<ModelRegistryEntry[]> {
    const params = new URLSearchParams();
    if (filters?.task) params.set('task', filters.task);
    if (filters?.backend) params.set('backend', filters.backend);
    const qs = params.toString();
    return this.request<ModelRegistryEntry[]>(`/models${qs ? `?${qs}` : ''}`);
  }

  registerModel(spec: ModelSpec): Promise<ModelRegistryEntry> {
    return this.request<ModelRegistryEntry>('/models/register', {
      method: 'POST',
      body: JSON.stringify(spec),
    });
  }

  loadModel(modelId: string, device?: string): Promise<LoadModelResponse> {
    return this.request<LoadModelResponse>(`/models/${encodeURIComponent(modelId)}/load`, {
      method: 'POST',
      body: JSON.stringify(device ? { device } : {}),
    });
  }

  unloadModel(modelId: string): Promise<LoadModelResponse> {
    return this.request<LoadModelResponse>(`/models/${encodeURIComponent(modelId)}/unload`, {
      method: 'POST',
    });
  }

  infer<T = unknown>(payload: InferenceRequest): Promise<InferenceResponse<T>> {
    return this.request<InferenceResponse<T>>('/infer', {
      method: 'POST',
      body: JSON.stringify(payload),
    });
  }

  stats(): Promise<InferenceStats> {
    return this.request<InferenceStats>('/stats');
  }

  listCatalog(filters?: { task?: ModelTask; backend?: BackendType }): Promise<ModelRegistryEntry[]> {
    const params = new URLSearchParams();
    if (filters?.task) params.set('task', filters.task);
    if (filters?.backend) params.set('backend', filters.backend);
    const qs = params.toString();
    return this.request<ModelRegistryEntry[]>(`/catalog${qs ? `?${qs}` : ''}`);
  }

  checkVramFit(payload: VramFitRequest): Promise<VramFitResult> {
    return this.request<VramFitResult>('/vram-fit', {
      method: 'POST',
      body: JSON.stringify(payload),
    });
  }
}

export function createAiLocalClient(options?: AiLocalClientOptions): AiLocalClient {
  return new AiLocalClient(options);
}

export async function listLocalModels(
  filters?: { task?: ModelTask; backend?: BackendType },
  baseUrl = '',
): Promise<ModelRegistryEntry[]> {
  return createAiLocalClient({ baseUrl: `${baseUrl}/api/ai-local` }).listCatalog(filters);
}

export async function checkVramFit(
  payload: VramFitRequest,
  baseUrl = '',
): Promise<VramFitResult> {
  return createAiLocalClient({ baseUrl: `${baseUrl}/api/ai-local` }).checkVramFit(payload);
}
