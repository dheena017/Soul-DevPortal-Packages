export type { BrowserRuntimeProbe, PackageMeta } from '../../internal/core';

export type BackendType =
  | 'cuda'
  | 'mps'
  | 'onnx-gpu'
  | 'onnx-cpu'
  | 'cpu'
  | 'webgpu'
  | 'wasm';

export type ModelTask =
  | 'text-generation'
  | 'embeddings'
  | 'classification'
  | 'image-generation'
  | 'speech-to-text'
  | 'vision';

export type ModelStatus = 'available' | 'loaded' | 'unloaded';

export interface CapabilityResponse {
  package: string;
  domain: string;
  available_engines: Record<string, boolean>;
  local_models: string[];
  cloud_apis: string[];
}

export interface DeviceInfo {
  index: number;
  name: string;
  total_vram_mb?: number | null;
  compute_capability?: string | null;
}

export interface RuntimeProbeResponse {
  torch: boolean;
  torch_version?: string | null;
  cuda_available: boolean;
  mps_available: boolean;
  diffusers: boolean;
  transformers: boolean;
  onnxruntime: boolean;
  onnxruntime_gpu: boolean;
  onnx_providers: string[];
  cpu_count: number;
  platform: string;
  python_version: string;
  devices: DeviceInfo[];
  recommended_backend: BackendType;
}

export interface ModelSpec {
  id: string;
  name: string;
  task: ModelTask;
  backend?: BackendType;
  format?: string;
  size_mb?: number;
  min_vram_mb?: number;
  quantization?: string | null;
  source?: string;
  tags?: string[];
}

export interface ModelRegistryEntry extends Required<Omit<ModelSpec, 'quantization'>> {
  quantization: string | null;
  status: ModelStatus;
  loaded_device?: string | null;
  loaded_at?: string | null;
}

export interface LoadModelResponse {
  model_id: string;
  status: ModelStatus;
  device?: string | null;
  message: string;
}

export interface InferenceRequest {
  model_id: string;
  task?: ModelTask;
  prompt?: string;
  inputs?: string[];
  max_tokens?: number;
  temperature?: number;
  parameters?: Record<string, unknown>;
  dry_run?: boolean;
}

export interface InferenceResponse<T = unknown> {
  model_id: string;
  task: ModelTask;
  backend: BackendType;
  output: T;
  latency_ms: number;
  dry_run: boolean;
  metadata: Record<string, unknown>;
}

export interface InferenceStats {
  total_requests: number;
  dry_run_requests: number;
  avg_latency_ms: number;
  loaded_models: string[];
  registered_models: number;
}

export interface VramFitRequest {
  model_id: string;
  available_vram_mb?: number | null;
  quantization?: string | null;
}

export interface VramFitResult {
  model_id: string;
  fits: boolean;
  required_vram_mb: number;
  available_vram_mb: number;
  headroom_mb: number;
  recommended_backend: BackendType;
  notes: string[];
}
