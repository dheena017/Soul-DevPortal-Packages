"""Interactive, demo, and CLI runner for @workspace/shader-graph."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

from pydantic import BaseModel

PKG_ROOT = Path(__file__).resolve().parent.parent
if str(PKG_ROOT) not in sys.path:
    sys.path.insert(0, str(PKG_ROOT))

from external import ShaderGraph, compile_shader_graph, get_health  # noqa: E402

SAMPLE_INPUT: dict[str, Any] = {'name': 'CustomShader', 'nodes': [{'id': 'demo-001', 'op': 'input', 'output_type': 'float', 'params': {'source': 'demo'}}], 'edges': [{'from_node': 'sample-from_node', 'from_port': 'out', 'to_node': 'sample-to_node', 'to_port': 'a'}]}


class _Ansi:
    """Lightweight ANSI color helper with Windows VT100 and NO_COLOR support."""

    def __init__(self, enabled: bool) -> None:
        if enabled and os.name == "nt":
            os.system("")
        self.enabled = enabled

    def _c(self, code: str, text: str) -> str:
        return f"\033[{code}m{text}\033[0m" if self.enabled else text

    def cyan(self, t: str) -> str: return self._c("96", t)
    def green(self, t: str) -> str: return self._c("92", t)
    def yellow(self, t: str) -> str: return self._c("93", t)
    def red(self, t: str) -> str: return self._c("91", t)
    def magenta(self, t: str) -> str: return self._c("95", t)
    def dim(self, t: str) -> str: return self._c("90", t)
    def bold(self, t: str) -> str: return self._c("1", t)


def _use_color(no_color: bool, as_json: bool) -> bool:
    if no_color or as_json or os.environ.get("NO_COLOR"):
        return False
    return sys.stdout.isatty()


def _prompt_str(label: str, default: str, c: _Ansi) -> str:
    raw = input(f"{c.cyan(label)} {c.yellow(f'[{default}]')}: ").strip()
    return raw or default


def _prompt_choice(label: str, choices: list[str], default: str, c: _Ansi) -> str:
    opts = "/".join(choices)
    while True:
        raw = input(f"{c.cyan(label)} ({opts}) {c.yellow(f'[{default}]')}: ").strip() or default
        if raw in choices:
            return raw
        print(f"  {c.red('Invalid choice.')} Choose one of: {opts}")


def _prompt_number(
    label: str,
    parser: type[int] | type[float],
    default: int | float,
    c: _Ansi,
    min_val: float | None = None,
    max_val: float | None = None,
) -> int | float:
    while True:
        raw = input(f"{c.cyan(label)} {c.yellow(f'[{default}]')}: ").strip()
        if not raw:
            return default
        try:
            val = parser(raw)
            if min_val is not None and val < min_val:
                print(f"  {c.red('Value must be >=')} {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"  {c.red('Value must be <=')} {max_val}.")
                continue
            return val
        except ValueError:
            print(f"  {c.red('Please enter a valid')} {parser.__name__}.")


def _prompt_bool(label: str, default: bool, c: _Ansi) -> bool:
    d_str = "y" if default else "n"
    raw = input(f"{c.cyan(label)} (y/n) {c.yellow(f'[{d_str}]')}: ").strip().lower()
    if not raw:
        return default
    return raw in {"y", "yes", "true", "1"}


def _prompt_json(label: str, default: Any, c: _Ansi) -> Any:
    preview = json.dumps(default)
    if len(preview) > 60:
        preview = preview[:57] + "..."
    while True:
        raw = input(f"{c.cyan(label)} (JSON) {c.yellow(f'[{preview}]')}: ").strip()
        if not raw:
            return default
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            print(f"  {c.red('Invalid JSON.')} Press Enter for default or enter valid JSON.")


def _prompt_list(label: str, default: list[Any], elem_parser: Any, c: _Ansi) -> list[Any]:
    preview = ", ".join(str(x) for x in default[:4]) + (", ..." if len(default) > 4 else "")
    while True:
        raw = input(f"{c.cyan(label)} (comma-separated or JSON) {c.yellow(f'[{preview}]')}: ").strip()
        if not raw:
            return default
        try:
            if raw.startswith("["):
                val = json.loads(raw)
                if isinstance(val, list):
                    return [elem_parser(x) for x in val]
            return [elem_parser(x.strip()) for x in raw.split(",") if x.strip()]
        except Exception:
            print(f"  {c.red('Invalid list input.')} Press Enter for default.")


def _to_data(obj: Any) -> Any:
    if isinstance(obj, BaseModel):
        return obj.model_dump()
    if isinstance(obj, list):
        return [_to_data(x) for x in obj]
    if isinstance(obj, dict):
        return {k: _to_data(v) for k, v in obj.items()}
    return obj


def collect_interactive_input(c: _Ansi) -> ShaderGraph:
    """Prompt the user interactively for ShaderGraph fields."""
    print(c.bold(c.cyan("=== @workspace/shader-graph — Interactive Runner ===")))
    data: dict[str, Any] = {}
    data['name'] = _prompt_str('name', 'CustomShader', c)
    item_nodes: dict[str, Any] = {}
    item_nodes['id'] = _prompt_str('nodes[0].id', 'demo-001', c)
    item_nodes['op'] = _prompt_choice('nodes[0].op', ['input', 'const', 'add', 'mul', 'mix', 'sin', 'normalize', 'output'], 'input', c)
    item_nodes['output_type'] = _prompt_choice('nodes[0].output_type', ['float', 'vec2', 'vec3', 'vec4'], 'float', c)
    item_nodes['params'] = {'source': 'demo'}
    data['nodes'] = [item_nodes]
    item_edges: dict[str, Any] = {}
    item_edges['from_node'] = _prompt_str('edges[0].from_node', 'sample-from_node', c)
    item_edges['from_port'] = _prompt_str('edges[0].from_port', 'out', c)
    item_edges['to_node'] = _prompt_str('edges[0].to_node', 'sample-to_node', c)
    item_edges['to_port'] = _prompt_str('edges[0].to_port', 'a', c)
    data['edges'] = [item_edges]
    return ShaderGraph.model_validate(data)


def run_demo() -> Any:
    """Execute compile_shader_graph with built-in sample input."""
    req = ShaderGraph.model_validate(SAMPLE_INPUT)
    return _to_data(compile_shader_graph(req))


def format_report(data: Any, elapsed_ms: float, c: _Ansi) -> str:
    """Format output for terminal display."""
    passed = data.get("passed", True) if isinstance(data, dict) else True
    badge = c.green("[PASSED]") if passed else c.red("[FAILED]")
    lines = [
        "",
        c.bold(c.cyan("=== @workspace/shader-graph Report ===")),
        f"{c.dim('Status  :')} {badge}",
        f"{c.dim('Elapsed :')} {elapsed_ms:.2f}ms",
        c.dim("Output  :"),
        json.dumps(data, indent=2, default=str),
    ]
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Run @workspace/shader-graph interactively or in demo mode.")
    p.add_argument("--demo", action="store_true", help="Run with built-in sample input.")
    p.add_argument("--health", action="store_true", help="Print package health/capability status.")
    p.add_argument("--input-json", help="JSON string or @file.json matching ShaderGraph.")
    p.add_argument("--json", action="store_true", help="Output result as JSON.")
    p.add_argument("--no-color", action="store_true", help="Disable ANSI colors.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    c = _Ansi(_use_color(args.no_color, args.json))
    try:
        if args.health:
            t0 = time.perf_counter(); res = _to_data(get_health())
        elif args.demo:
            t0 = time.perf_counter()
            res = run_demo()
        elif args.input_json:
            raw = Path(args.input_json[1:]).read_text(encoding="utf-8") if args.input_json.startswith("@") else args.input_json
            req = ShaderGraph.model_validate_json(raw)
            t0 = time.perf_counter()
            res = _to_data(compile_shader_graph(req))
        else:
            req = collect_interactive_input(c)
            t0 = time.perf_counter()
            res = _to_data(compile_shader_graph(req))
    except (KeyboardInterrupt, EOFError):
        print(f"\n{c.yellow('Cancelled by user.')}")
        return 130
    except Exception as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}, indent=2))
        else:
            print(f"\n{c.red('[ERROR]')} {exc}")
        return 1
    except Exception as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}, indent=2))
        else:
            print(f"\n{c.red('[ERROR]')} {exc}")
        return 1

    elapsed = (time.perf_counter() - t0) * 1000
    print(json.dumps(res, indent=2, default=str) if args.json else format_report(res, elapsed, c))
    if isinstance(res, dict) and res.get("passed") is False:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
