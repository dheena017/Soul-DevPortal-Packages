import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  DSPNode,
  EditGraphPlan,
  EditGraphRequest,
  RegionSelection,
  RegionValidationResult,
  SilenceDetectRequest,
  SilenceDetectResult,
  WaveformPeaksRequest,
  WaveformPeaksResult,
} from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function formatTimecode(seconds: number): string {
  const mins = Math.floor(Math.max(0, seconds) / 60);
  const secs = Math.max(0, seconds) % 60;
  return `${String(mins).padStart(2, '0')}:${secs.toFixed(2).padStart(5, '0')}`;
}

export function createAudioEditorClient(baseUrl = '/api/audio-editor') {
  return {
    async getPresets(): Promise<Record<string, DSPNode[]>> {
      const res = await fetch(`${baseUrl}/effects/presets`);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async validateRegions(
      sourceDurationSec: number,
      regions: RegionSelection[]
    ): Promise<RegionValidationResult> {
      const res = await fetch(`${baseUrl}/regions/validate`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ source_duration_sec: sourceDurationSec, regions }),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async compileGraph(req: EditGraphRequest): Promise<EditGraphPlan> {
      const res = await fetch(`${baseUrl}/graph/compile`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async computeWaveformPeaks(req: WaveformPeaksRequest): Promise<WaveformPeaksResult> {
      const res = await fetch(`${baseUrl}/waveform/peaks`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async detectSilence(req: SilenceDetectRequest): Promise<SilenceDetectResult> {
      const res = await fetch(`${baseUrl}/silence/detect`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
