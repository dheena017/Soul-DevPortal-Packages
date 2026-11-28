# Soul Monorepo Packages (`Soul-DevPortal-Packages`)

> **Enterprise Shared Polyglot Infrastructure**  
> Centralized configuration presets, universal 5-column logging & telemetry, and high-performance process supervision for all micro-applications in the Soul DevPortal workspace.

---

## 📦 Packages Overview

The `Soul-DevPortal-Packages` directory (hosted at `https://github.com/dheena017/Soul-DevPortal-Packages.git`) houses **78** polyglot packages: 3 foundational infrastructure packages below, 4 Layer 0–1 Core/AI packages, and 71 Layer 2 studio domain packages:

| Package | NPM Scope | Python Distribution | Description |
| :--- | :--- | :--- | :--- |
| [**`config`**](./config/README.md) | `@workspace/config` | `workspace-config` | Centralized TypeScript compiler presets, Tailwind CSS v4 design system, Prettier/ESLint configs, and canonical network port topology. |
| [**`logger`**](./logger/README.md) | `@workspace/logger` | `workspace-logger` | Universal 5-column ANSI terminal logging, Vite HMR browser bridge, FastAPI request middleware, AI telemetry, and Unicode banners. |
| [**`runner`**](./runner/README.md) | `@workspace/runner` | `workspace-runner` | High-performance process supervision with Windows Job Objects, Linux process groups, active HTTP/TCP socket healthchecks, and interactive hotkeys. |

---

## 🏛️ Architectural Pattern: Strict 2-Tier Architecture

All packages in this directory adhere to a uniform **2-tier modular architecture**:

```text
<package>/
├── Preview/                   # 0. Interactive & Demo Runners + Website Preview
│   ├── preview.json           # Manifest (runCommand, demoCommand, sampleInputs)
│   ├── USAGE.md               # Standardized CLI usage guide
│   └── run_<pkg_snake>.py     # Interactive + --demo + --json + --health runner
│
├── internal/                  # 1. Core Engines (Private Implementation)
│   ├── __init__.py            # Internal exports
│   └── *.py                   # Single-responsibility internal modules
│
├── external/                  # 2. Public Interface (Consumers & CLI)
│   ├── __init__.py            # Public unified facade with explicit __all__
│   └── run_*.py               # Standalone CLI tools & module entrypoints
│
├── tests/                     # 3. Verification Suite
│   ├── test_internal.py       # Unit tests for internal mechanics
│   └── test_external.py       # Parity, route & Preview runner tests
│
├── package.json               # NPM workspace manifest (run, demo, demo:json, test)
├── pyproject.toml             # Python PEP 621 manifest (setuptools discovery)
├── setup.py                   # Legacy setuptools build compatibility
└── README.md                  # Comprehensive documentation & Running Scripts guide
```

---

## 📜 Architectural Rules & Guidelines

For detailed design principles, file naming standards, and coding rules, see:
👉 [**`RULES.md`**](./RULES.md)

### Quick Rule Summary:
1. **Strict 2-Tier Separation**: Private logic stays in `internal/`; public APIs and CLI tools live in `external/`.
2. **Standard Python File Identifiers**: All Python files use snake_case (`run_dev.py`, `run_ports.py`). No hyphens (`-`) in `.py` filenames.
3. **No Redundant Aliases**: Canonical functions only. No duplicate functions or bare variable assignments (`alias = original`).
4. **Clean Imports**: No nested `try...except ImportError` ladders. Sibling internal imports use relative syntax (`from .env import ...`).
5. **Manifest Parity**: Every package maintains matching `package.json`, `pyproject.toml`, `setup.py`, and `README.md`.
6. **Zero-Warning Tests**: Every change must pass unit tests in `tests/` before landing.

---

## 🚀 Getting Started

### Python Development (Editable Install)

To install all workspace packages in editable mode:

```bash
pip install -e ./config
pip install -e ./logger
pip install -e ./runner
```

### TypeScript / JavaScript (NPM Workspaces)

From the monorepo root:

```bash
npm install
```

---

## 🧪 Monorepo Package Test Suite

Run tests across all packages in a single command:

```bash
npm run pkg:test:all
```

Or scaffold/update package skeletons:

```bash
npm run pkg:scaffold
```

For the full **78-Package Studio & AI Ecosystem Map** (3 infra packages, Layer 0 `core`, Layer 1 `ai-agents`/`ai-router`/`ai-local`, and 71 packages across 13 Domains), see [Soul-DevPortal-Docs/02-packages-architecture/main.md](../Soul-DevPortal-Docs/02-packages-architecture/main.md).
