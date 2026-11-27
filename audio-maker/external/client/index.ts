import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  DialoguePlanRequest,
  DialoguePlanResult,
  EngineRecommendRequest,
  EngineRecommendResult,
  EngineSpec,
  MusicRequest,
  SSMLValidationResult,
  SfxPreset,
  SynthesisJobPlan,
  TTSEngine,
  TTSRequest,
  VoicePreset,
} from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function estimateSpeechDurationSec(text: string, speed = 1.0): number {
  const words = text.trim().split(/\s+/).filter(Boolean).length;
  return Number(((words / 2.5) / Math.max(speed, 0.25)).toFixed(2));
}

export function createAudioMakerClient(baseUrl = '/api/audio-maker') {
  return {
    async listModels(): Promise<EngineSpec[]> {
      const res = await fetch(`${baseUrl}/models`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async listVoices(engine?: TTSEngine, language?: string): Promise<VoicePreset[]> {
      const params = new URLSearchParams();
      if (engine) params.set('engine', engine);
      if (language) params.set('language', language);
      const qs = params.toString();
      const res = await fetch(`${baseUrl}/voices${qs ? `?${qs}` : ''}`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async listSfxPresets(): Promise<SfxPreset[]> {
      const res = await fetch(`${baseUrl}/sfx-presets`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async validateTts(text: string, isSsml = false, speed = 1.0): Promise<SSMLValidationResult> {
      const res = await fetch(`${baseUrl}/tts/validate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text, is_ssml: isSsml, speed }),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async planTts(req: TTSRequest): Promise<SynthesisJobPlan> {
      const res = await fetch(`${baseUrl}/tts/plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async planDialogue(req: DialoguePlanRequest): Promise<DialoguePlanResult> {
      const res = await fetch(`${baseUrl}/tts/dialogue-plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async planMusic(req: MusicRequest): Promise<SynthesisJobPlan> {
      const res = await fetch(`${baseUrl}/music/plan`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async recommendEngine(req: EngineRecommendRequest): Promise<EngineRecommendResult> {
      const res = await fetch(`${baseUrl}/recommend`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
