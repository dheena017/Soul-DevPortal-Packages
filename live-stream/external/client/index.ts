import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { HLSLadderPlan, HLSLadderRequest, LiveKitGrantClaims, RoomGrantRequest } from './types';

export * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createLiveStreamClient(baseUrl = '/api/live-stream') {
  return {
    async createRoomGrant(req: RoomGrantRequest): Promise<LiveKitGrantClaims> {
      const res = await fetch(`${baseUrl}/room/grant`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
    async buildHlsLadder(req: HLSLadderRequest): Promise<HLSLadderPlan> {
      const res = await fetch(`${baseUrl}/hls/ladder`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(req),
      });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return res.json();
    },
  };
}
