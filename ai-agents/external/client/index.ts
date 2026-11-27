import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  AgentModelSpec,
  AgentRunRecord,
  AgentRunRequest,
  EnhancePromptRequest,
  EnhancePromptResult,
  ShotListPlan,
} from './types';

export type {
  AgentModelSpec,
  AgentRunRecord,
  AgentRunRequest,
  CapabilityResponse,
  EnhancePromptRequest,
  EnhancePromptResult,
  LLMProvider,
  PackageMeta,
  PromptTaskType,
  ShotItem,
  ShotListPlan,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export async function listAgentModels(baseUrl = ''): Promise<AgentModelSpec[]> {
  const res = await fetch(`${baseUrl}/api/ai-agents/models`);
  if (!res.ok) throw new Error(`Failed to list agent models: ${res.status}`);
  return res.json() as Promise<AgentModelSpec[]>;
}

export async function enhancePrompt(
  req: EnhancePromptRequest,
  baseUrl = ''
): Promise<EnhancePromptResult> {
  const res = await fetch(`${baseUrl}/api/ai-agents/enhance-prompt`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to enhance prompt: ${res.status}`);
  return res.json() as Promise<EnhancePromptResult>;
}

export async function planShotList(
  concept: string,
  numShots = 3,
  totalDurationSec = 15,
  baseUrl = ''
): Promise<ShotListPlan> {
  const params = new URLSearchParams({
    concept,
    num_shots: String(numShots),
    total_duration_sec: String(totalDurationSec),
  });
  const res = await fetch(`${baseUrl}/api/ai-agents/shot-list/plan?${params.toString()}`);
  if (!res.ok) throw new Error(`Failed to plan shot list: ${res.status}`);
  return res.json() as Promise<ShotListPlan>;
}

export async function createAgentRun(
  req: AgentRunRequest,
  baseUrl = ''
): Promise<AgentRunRecord> {
  const res = await fetch(`${baseUrl}/api/ai-agents/runs`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(req),
  });
  if (!res.ok) throw new Error(`Failed to record agent run: ${res.status}`);
  return res.json() as Promise<AgentRunRecord>;
}

export async function listAgentRuns(baseUrl = ''): Promise<AgentRunRecord[]> {
  const res = await fetch(`${baseUrl}/api/ai-agents/runs`);
  if (!res.ok) throw new Error(`Failed to list agent runs: ${res.status}`);
  return res.json() as Promise<AgentRunRecord[]>;
}
