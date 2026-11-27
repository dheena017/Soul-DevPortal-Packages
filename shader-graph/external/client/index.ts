import { PACKAGE_META, type PackageMeta } from '../../internal/core';
import type {
  CompiledShader,
  ShaderGraph,
  ShaderHealthStatus,
  ShaderPortType,
} from './types';

export type {
  CompiledShader,
  PackageMeta,
  ShaderEdge,
  ShaderGraph,
  ShaderHealthStatus,
  ShaderNode,
  ShaderOp,
  ShaderPortType,
} from './types';

export function getPackageMeta(): PackageMeta {
  return PACKAGE_META;
}

export function isCompatiblePortType(fromType: ShaderPortType, toType: ShaderPortType): boolean {
  return fromType === toType || fromType === 'float';
}

export function createDefaultShaderGraph(name = 'BasicGradient'): ShaderGraph {
  return {
    name,
    nodes: [
      { id: 'uv', op: 'input', output_type: 'vec3' },
      { id: 'out', op: 'output', output_type: 'vec4' },
    ],
    edges: [{ from_node: 'uv', from_port: 'out', to_node: 'out', to_port: 'color' }],
  };
}

export async function fetchShaderHealth(baseUrl = ''): Promise<ShaderHealthStatus> {
  const res = await fetch(`${baseUrl}/api/shader-graph/health`);
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<ShaderHealthStatus>;
}

export async function compileShaderGraph(
  graph: ShaderGraph,
  baseUrl = '',
): Promise<CompiledShader> {
  const res = await fetch(`${baseUrl}/api/shader-graph/compile`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(graph),
  });
  if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`);
  return res.json() as Promise<CompiledShader>;
}
