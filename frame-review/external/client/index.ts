import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  CommentStatus,
  DeleteCommentResult,
  FrameComment,
  FrameCommentCreate,
  FrameCommentUpdate,
  TimecodeResult,
} from './types';

export type * from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function timecodeToFrame(
  timecode: string,
  fps = 24,
  dropFrame = false,
  baseUrl = '/api/frame-review'
): Promise<TimecodeResult> {
  const res = await fetch(`${baseUrl}/timecode/to-frame`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ timecode, fps, drop_frame: dropFrame }),
  });
  if (!res.ok) throw new Error(`timecodeToFrame failed: ${res.status}`);
  return res.json() as Promise<TimecodeResult>;
}

export async function frameToTimecode(
  frameIndex: number,
  fps = 24,
  dropFrame = false,
  baseUrl = '/api/frame-review'
): Promise<TimecodeResult> {
  const res = await fetch(`${baseUrl}/timecode/from-frame`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ frame_index: frameIndex, fps, drop_frame: dropFrame }),
  });
  if (!res.ok) throw new Error(`frameToTimecode failed: ${res.status}`);
  return res.json() as Promise<TimecodeResult>;
}

export async function createFrameComment(
  payload: FrameCommentCreate,
  baseUrl = '/api/frame-review'
): Promise<FrameComment> {
  const res = await fetch(`${baseUrl}/comments`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(`createFrameComment failed: ${res.status}`);
  return res.json() as Promise<FrameComment>;
}

export async function listFrameComments(
  assetId: string,
  status?: CommentStatus,
  baseUrl = '/api/frame-review'
): Promise<FrameComment[]> {
  const qs = status ? `?status=${encodeURIComponent(status)}` : '';
  const res = await fetch(`${baseUrl}/comments/${encodeURIComponent(assetId)}${qs}`);
  if (!res.ok) throw new Error(`listFrameComments failed: ${res.status}`);
  return res.json() as Promise<FrameComment[]>;
}

export async function updateFrameComment(
  commentId: string,
  payload: FrameCommentUpdate,
  baseUrl = '/api/frame-review'
): Promise<FrameComment> {
  const res = await fetch(`${baseUrl}/comments/${encodeURIComponent(commentId)}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });
  if (!res.ok) throw new Error(`updateFrameComment failed: ${res.status}`);
  return res.json() as Promise<FrameComment>;
}

export async function deleteFrameComment(
  commentId: string,
  baseUrl = '/api/frame-review'
): Promise<DeleteCommentResult> {
  const res = await fetch(`${baseUrl}/comments/${encodeURIComponent(commentId)}`, {
    method: 'DELETE',
  });
  if (!res.ok) throw new Error(`deleteFrameComment failed: ${res.status}`);
  return res.json() as Promise<DeleteCommentResult>;
}
