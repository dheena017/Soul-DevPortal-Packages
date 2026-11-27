export type { PackageMeta } from '../../internal/core';

export type LLMProvider = 'openai' | 'anthropic' | 'google-genai';
export type PromptTaskType = 'scriptwriting' | 'shot_list' | 'video_prompt' | 'image_prompt' | 'general';

export interface CapabilityResponse {
  package: string;
  domain: string;
  available_engines: Record<string, boolean>;
  local_models: string[];
  cloud_apis: string[];
}

export interface AgentModelSpec {
  id: string;
  provider: LLMProvider;
  display_name: string;
  context_window: number;
  supports_structured_json: boolean;
  supports_vision: boolean;
  input_cost_per_1m: number;
  output_cost_per_1m: number;
}

export interface EnhancePromptRequest {
  prompt: string;
  task_type?: PromptTaskType;
  tone?: string;
  target_duration_sec?: number;
}

export interface EnhancePromptResult {
  original_prompt: string;
  enhanced_prompt: string;
  system_instruction: string;
  task_type: PromptTaskType;
}

export interface ShotItem {
  shot_number: number;
  camera_angle: string;
  visual_description: string;
  duration_sec: number;
  audio_cue: string;
}

export interface ShotListPlan {
  title: string;
  total_duration_sec: number;
  shots: ShotItem[];
}

export interface AgentRunRequest {
  agent_role?: string;
  model_id?: string;
  prompt: string;
  output_json?: Record<string, unknown>;
  tokens_used?: number;
  latency_ms?: number;
}

export interface AgentRunRecord {
  run_id: string;
  agent_role: string;
  model_id: string;
  prompt: string;
  output_json?: Record<string, unknown> | null;
  tokens_used: number;
  latency_ms: number;
  created_at: string;
}
