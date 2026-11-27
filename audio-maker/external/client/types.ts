export type { PackageMeta } from '../../internal/core';

export type TTSEngine = 'kokoro_82m' | 'fish_drama_3' | 'breeze_tts_2' | 'chatterbox';
export type MusicEngine = 'ace_step_1_5' | 'musicgen_large';

export interface TTSRequest {
  text: string;
  engine?: TTSEngine;
  voice_id?: string;
  language?: string;
  speed?: number;
  pitch_semitones?: number;
  reference_audio_path?: string | null;
  is_ssml?: boolean;
  sample_rate_hz?: number;
}

export interface MusicRequest {
  prompt: string;
  engine?: MusicEngine;
  duration_sec?: number;
  bpm?: number | null;
  musical_key?: string | null;
  lyrics?: string | null;
  guidance_scale?: number;
  seed?: number | null;
}

export interface SSMLValidationResult {
  valid: boolean;
  is_ssml: boolean;
  plain_text: string;
  word_count: number;
  break_total_ms: number;
  estimated_duration_sec: number;
  errors: string[];
}

export interface EngineSpec {
  id: string;
  kind: 'tts' | 'music';
  display_name: string;
  native_sample_rate_hz: number;
  supports_voice_cloning: boolean;
  supports_ssml: boolean;
  vram_mb: number;
}

export interface SynthesisJobPlan {
  job_type: 'tts' | 'music';
  engine: string;
  chunks: string[];
  chunk_count: number;
  estimated_duration_sec: number;
  sample_rate_hz: number;
  estimated_vram_mb: number;
  warnings: string[];
  metadata: Record<string, string>;
}

export interface VoicePreset {
  id: string;
  engine: TTSEngine;
  display_name: string;
  language: string;
  gender: 'female' | 'male' | 'neutral';
  style: string;
}

export interface DialogueLine {
  speaker: string;
  text: string;
  voice_id?: string | null;
  engine?: TTSEngine | null;
  pause_after_ms?: number;
}

export interface DialoguePlanRequest {
  lines: DialogueLine[];
  default_engine?: TTSEngine;
  default_voice_id?: string;
  speed?: number;
}

export interface DialogueSegment {
  index: number;
  speaker: string;
  engine: string;
  voice_id: string;
  text: string;
  start_sec: number;
  end_sec: number;
}

export interface DialoguePlanResult {
  segment_count: number;
  total_duration_sec: number;
  speakers: string[];
  segments: DialogueSegment[];
}

export interface SfxPreset {
  id: string;
  name: string;
  category: 'ui' | 'sci-fi' | 'ambient' | 'impact';
  oscillator_type: 'sine' | 'triangle' | 'sawtooth' | 'square';
  frequency_hz: number;
  duration_sec: number;
  attack_sec: number;
  decay_sec: number;
  sustain: number;
  release_sec: number;
  filter_cutoff_hz: number;
}

export interface EngineRecommendRequest {
  kind?: 'tts' | 'music';
  max_vram_mb?: number | null;
  needs_voice_cloning?: boolean;
  needs_ssml?: boolean;
  needs_vocals?: boolean;
}

export interface EngineRecommendResult {
  recommended: EngineSpec | null;
  alternatives: EngineSpec[];
  reason: string;
}
