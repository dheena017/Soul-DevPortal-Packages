import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  BeatAnalysisRequest,
  BeatGridResult,
  KeyEstimateResult,
  SpectralSummary,
  SpectrumBin,
} from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function hzToMidi(freqHz: number): number {
  if (freqHz <= 0) return 0;
  return Number((69 + 12 * Math.log2(freqHz / 440)).toFixed(2));
}

export function createAudioAnalyzerClient(baseUrl = '/api/audio-analyzer') {
  return {
    async analyzeBeats(req: BeatAnalysisRequest): Promise<BeatGridResult> {
      const res = await fetch(`${baseUrl}/analyze/beats`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async analyzeKey(chroma12: number[]): Promise<KeyEstimateResult> {
      const res = await fetch(`${baseUrl}/analyze/key`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ chroma_12: chroma12 }),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async analyzeSpectrum(bins: SpectrumBin[]): Promise<SpectralSummary> {
      const res = await fetch(`${baseUrl}/analyze/spectrum`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(bins),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
