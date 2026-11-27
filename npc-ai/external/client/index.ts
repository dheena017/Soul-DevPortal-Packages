import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  BTNode,
  BTNodeStatus,
  BTTickRequest,
  BTTickResult,
  BlackboardValue,
  CompareOp,
  NpcAIHealthStatus,
  UtilitySelectRequest,
  UtilitySelectResult,
} from './types';

export type {
  BTNode,
  BTNodeKind,
  BTNodeStatus,
  BTTickRequest,
  BTTickResult,
  Blackboard,
  BlackboardValue,
  CompareOp,
  NpcAIHealthStatus,
  PackageMeta,
  UtilityAction,
  UtilitySelectRequest,
  UtilitySelectResult,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function createConditionNode(
  id: string,
  key: string,
  expected: BlackboardValue,
  op: CompareOp = 'eq',
): BTNode {
  return { id, kind: 'condition', key, expected, op };
}

export function isTerminalStatus(status: BTNodeStatus): boolean {
  return status === 'SUCCESS' || status === 'FAILURE';
}

export async function fetchNpcAIHealth(baseUrl = ''): Promise<NpcAIHealthStatus> {
  const res = await fetch(`${baseUrl}/api/npc-ai/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<NpcAIHealthStatus>;
}

export async function tickBehaviorTree(
  req: BTTickRequest,
  baseUrl = '',
): Promise<BTTickResult> {
  const res = await fetch(`${baseUrl}/api/npc-ai/tick`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<BTTickResult>;
}

export async function selectUtilityAction(
  req: UtilitySelectRequest,
  baseUrl = '',
): Promise<UtilitySelectResult> {
  const res = await fetch(`${baseUrl}/api/npc-ai/utility/select`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<UtilitySelectResult>;
}
