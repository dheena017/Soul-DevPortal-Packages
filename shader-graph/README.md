# @workspace/shader-graph — Procedural Textures & Shaders

> **Domain**: 11. Game Dev & Physics · **Layer**: Layer 2 · **Python**: `workspace-shader-graph`

GLSL/WGSL node shader graph and PBR texture map generator.

## What Is @workspace/shader-graph Used For?
- **Visual Node-to-GLSL Compilation**: Convert `@xyflow/react` node graphs (`ShaderGraph`) into validated GLSL ES 3.00 fragment shaders (`compileShaderGraph`) with topological ordering.
- **Live Port Type Checking**: Validate node edge connections (`isCompatiblePortType`) in the browser before sending graphs to the compiler.
- **Starter Shader Scaffolding**: Bootstrap new material graphs (`createDefaultShaderGraph`) with pre-wired UV input and fragment output nodes.
- **Material Editor & Three.js Pipelines**: Power interactive WebGL/Three.js material editors with FastAPI-backed cycle detection and error reporting.

## Stack
- **Frontend (React 19 + Vite 8 + Tailwind 4)**: React 19, Vite 8, Tailwind 4 (`three`, `@xyflow/react`)
- **Backend (FastAPI + SQLite WAL)**: FastAPI, SQLite WAL (`fastapi`, `pydantic`, `numpy`, `pillow`)

## Python Exports (`shader_graph.external`)
- **Router**: `router`
- **Functions / Classes**: `compile_shader_graph`, `get_health`
- **Models / Enums**: `CompiledShader`, `ShaderEdge`, `ShaderGraph`, `ShaderHealthStatus`, `ShaderNode`, `ShaderOp`, `ShaderPortType`

## FastAPI Routes
- `GET /api/shader-graph/health` -> `ShaderHealthStatus` — Report shader-graph service status.
- `POST /api/shader-graph/compile` -> `CompiledShader` — Validate and compile a `ShaderGraph` DAG into GLSL ES 3.00.

## TypeScript Exports (`@workspace/shader-graph`)
- **Functions**: `getPackageMeta`, `isCompatiblePortType`, `createDefaultShaderGraph`, `fetchShaderHealth`, `compileShaderGraph`
- **Types**: `CompiledShader`, `PackageMeta`, `ShaderEdge`, `ShaderGraph`, `ShaderHealthStatus`, `ShaderNode`, `ShaderOp`, `ShaderPortType`

## Quick Start

```ts
import { getPackageMeta, isCompatiblePortType, createDefaultShaderGraph } from '@workspace/shader-graph';
```

```python
from shader_graph.external import router, compile_shader_graph
```

## Running Scripts (Preview)

| Mode | Command |
| :--- | :--- |
| **Script Run (Interactive)** | `python Preview/run_shader_graph.py` |
| **Demo Run** | `python Preview/run_shader_graph.py --demo` |
| **JSON Demo** | `python Preview/run_shader_graph.py --demo --json` |
| **NPM Shortcuts** | `npm run run` / `npm run demo` |

See [Preview/USAGE.md](./Preview/USAGE.md) for full options and sample inputs.
