export type { PackageMeta } from '../../internal/core';

export type ShaderPortType = 'float' | 'vec2' | 'vec3' | 'vec4';
export type ShaderOp = 'input' | 'const' | 'add' | 'mul' | 'mix' | 'sin' | 'normalize' | 'output';

export interface ShaderNode {
  id: string;
  op: ShaderOp;
  output_type?: ShaderPortType;
  params?: Record<string, number | number[] | string>;
}

export interface ShaderEdge {
  from_node: string;
  from_port?: string;
  to_node: string;
  to_port?: string;
}

export interface ShaderGraph {
  name: string;
  nodes: ShaderNode[];
  edges: ShaderEdge[];
}

export interface CompiledShader {
  name: string;
  valid: boolean;
  topological_order: string[];
  glsl_fragment: string;
  errors: string[];
}

export interface ShaderHealthStatus {
  package: string;
  domain: string;
  status: 'ok';
  target_glsl: string;
}
