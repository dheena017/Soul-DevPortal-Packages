import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AABBBody,
  CollisionPair2D,
  Game2DHealthStatus,
  Step2DRequest,
  Step2DResult,
  Vec2,
} from './types';

export type {
  AABBBody,
  CollisionPair2D,
  Game2DHealthStatus,
  PackageMeta,
  Step2DRequest,
  Step2DResult,
  Vec2,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function aabbIntersects(a: AABBBody, b: AABBBody): boolean {
  return (
    a.x < b.x + b.width &&
    a.x + a.width > b.x &&
    a.y < b.y + b.height &&
    a.y + a.height > b.y
  );
}

export function vec2Distance(a: Vec2, b: Vec2): number {
  return Math.hypot(b.x - a.x, b.y - a.y);
}

export async function fetchGame2DHealth(baseUrl = ''): Promise<Game2DHealthStatus> {
  const res = await fetch(`${baseUrl}/api/game-2d/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<Game2DHealthStatus>;
}

export async function step2DWorld(
  req: Step2DRequest,
  baseUrl = '',
): Promise<Step2DResult> {
  const res = await fetch(`${baseUrl}/api/game-2d/step`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<Step2DResult>;
}

export async function detectAabbCollisions(
  bodies: AABBBody[],
  baseUrl = '',
): Promise<CollisionPair2D[]> {
  const res = await fetch(`${baseUrl}/api/game-2d/collisions`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(bodies),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<CollisionPair2D[]>;
}
