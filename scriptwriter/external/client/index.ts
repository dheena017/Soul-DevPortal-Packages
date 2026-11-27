import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type { ParsedScreenplay, ShotItem } from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function parseScreenplay(
  fountainText: string,
  title?: string,
  baseUrl = '/api/scriptwriter'
): Promise<ParsedScreenplay> {
  const res = await fetch(`${baseUrl}/parse`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ fountain_text: fountainText, title }),
  });
  if (!res.ok) throw new Error(`parseScreenplay failed: ${res.status}`);
  return res.json() as Promise<ParsedScreenplay>;
}

export async function extractShotList(
  fountainText: string,
  title?: string,
  baseUrl = '/api/scriptwriter'
): Promise<ShotItem[]> {
  const res = await fetch(`${baseUrl}/shot-list`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ fountain_text: fountainText, title }),
  });
  if (!res.ok) throw new Error(`extractShotList failed: ${res.status}`);
  return res.json() as Promise<ShotItem[]>;
}
