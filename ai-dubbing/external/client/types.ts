export type { PackageMeta } from '../../internal/core';

export type DubbingStage = 'asr' | 'tts' | 'translation';

export type SubtitleFormat = 'srt' | 'vtt';

export interface DubbingModelSpec {
  id: string;
  name: string;
  stage: DubbingStage;
  languages: string[];
  supports_voice_cloning: boolean;
  min_vram_gb: number;
  is_local: boolean;
  notes: string;
}

export interface SpeakerVoiceProfile {
  speaker_id: string;
  voice_id?: string | null;
  reference_audio?: string | null;
  pitch_shift_semitones?: number;
}

export interface TranscriptSegment {
  id: string;
  start_ms: number;
  end_ms: number;
  text: string;
  speaker_id?: string;
}

export interface DubbingSegmentPlan {
  id: string;
  speaker_id: string;
  source_start_ms: number;
  source_end_ms: number;
  source_duration_ms: number;
  target_text: string;
  estimated_tts_ms: number;
  dubbed_duration_ms: number;
  overflow_ms: number;
  gap_before_ms: number;
  speed_ratio: number;
  needs_time_stretch: boolean;
  ffmpeg_atempo_filter: string;
}

export interface DubbingPlanRequest {
  segments: TranscriptSegment[];
  source_lang?: string;
  target_lang?: string;
  asr_model?: string;
  tts_model?: string;
  translation_model?: string;
  voice_cloning?: boolean;
  speaker_profiles?: SpeakerVoiceProfile[];
  target_wpm?: number;
  min_speed_ratio?: number;
  max_speed_ratio?: number;
}

export interface DubbingPlanResult {
  asr_model: string;
  tts_model: string;
  translation_model: string;
  source_lang: string;
  target_lang: string;
  speakers: string[];
  segments: DubbingSegmentPlan[];
  total_source_ms: number;
  total_dubbed_ms: number;
  total_overflow_ms: number;
  max_speed_ratio_used: number;
  ffmpeg_filter_complex: string;
  warnings: string[];
}

export interface SubtitleParseRequest {
  content: string;
  format?: SubtitleFormat;
  default_speaker_id?: string;
}

export interface SubtitleExportRequest {
  segments: TranscriptSegment[];
  include_speaker_prefix?: boolean;
}

export interface FfmpegMixRequest {
  plan: DubbingPlanResult;
  background_audio_input?: string | null;
  output_path?: string;
  duck_db?: number;
}

export interface FfmpegMixPlan {
  filter_complex: string;
  command_args: string[];
  command_preview: string;
}
