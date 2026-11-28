"""Interactive, demo, and CLI runner for @workspace/config."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

PKG_ROOT = Path(__file__).resolve().parent.parent
if str(PKG_ROOT) not in sys.path:
    sys.path.insert(0, str(PKG_ROOT))

from external import DESIGN_TOKENS, MONOREPO_PROJECTS, PORT_REGISTRY, get_project_ports  # noqa: E402


class _Ansi:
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
    def dim(self, t: str) -> str: return self._c("90", t)
    def bold(self, t: str) -> str: return self._c("1", t)


def _use_color(no_color: bool, as_json: bool) -> bool:
    if no_color or as_json or os.environ.get("NO_COLOR"):
        return False
    return sys.stdout.isatty()


def _prompt_str(label: str, default: str, c: _Ansi) -> str:
    raw = input(f"{c.cyan(label)} {c.yellow(f'[{default}]')}: ").strip()
    return raw or default


def run_demo() -> dict[str, Any]:
    sample_id = next(iter(PORT_REGISTRY), "soul-devportal")
    ports = get_project_ports(sample_id)
    return {
        "package": "config",
        "project_id": sample_id,
        "ports": ports,
        "total_projects": len(MONOREPO_PROJECTS),
        "token_groups": list(DESIGN_TOKENS.keys()),
    }


def collect_interactive_input(c: _Ansi) -> dict[str, Any]:
    print(c.bold(c.cyan("=== @workspace/config — Port & Token Inspector ===")))
    default_id = next(iter(PORT_REGISTRY), "soul-devportal")
    project_id = _prompt_str("Project ID", default_id, c)
    return {"project_id": project_id}


def format_report(data: dict[str, Any], elapsed_ms: float, c: _Ansi) -> str:
    lines = [
        "",
        c.bold(c.cyan("=== Config Inspection Report ===")),
        f"{c.dim('Status   :')} {c.green('[OK]')}",
        f"{c.dim('Project  :')} {data.get('project_id')}",
        f"{c.dim('Ports    :')} {json.dumps(data.get('ports', {}))}",
        f"{c.dim('Registry :')} {data.get('total_projects')} monorepo projects",
        f"{c.dim('Tokens   :')} {', '.join(data.get('token_groups', []))}",
        f"{c.dim('Elapsed  :')} {elapsed_ms:.2f}ms",
    ]
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Inspect @workspace/config ports and design tokens.")
    p.add_argument("--demo", action="store_true", help="Run with built-in sample input.")
    p.add_argument("--health", action="store_true", help="Print package health/registry summary.")
    p.add_argument("--project-id", help="Project ID to inspect.")
    p.add_argument("--input-json", help="JSON string or @file.json with {'project_id': ...}.")
    p.add_argument("--json", action="store_true", help="Output result as JSON.")
    p.add_argument("--no-color", action="store_true", help="Disable ANSI colors.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    c = _Ansi(_use_color(args.no_color, args.json))
    t0 = time.perf_counter()
    try:
        if args.health:
            res = {"package": "config", "status": "ok", "projects": len(MONOREPO_PROJECTS)}
        elif args.demo:
            res = run_demo()
        elif args.input_json:
            raw = Path(args.input_json[1:]).read_text(encoding="utf-8") if args.input_json.startswith("@") else args.input_json
            payload = json.loads(raw)
            pid = payload.get("project_id", next(iter(PORT_REGISTRY), "soul-devportal"))
            res = {"package": "config", "project_id": pid, "ports": get_project_ports(pid), "total_projects": len(MONOREPO_PROJECTS), "token_groups": list(DESIGN_TOKENS.keys())}
        elif args.project_id:
            res = {"package": "config", "project_id": args.project_id, "ports": get_project_ports(args.project_id), "total_projects": len(MONOREPO_PROJECTS), "token_groups": list(DESIGN_TOKENS.keys())}
        else:
            inp = collect_interactive_input(c)
            pid = inp["project_id"]
            res = {"package": "config", "project_id": pid, "ports": get_project_ports(pid), "total_projects": len(MONOREPO_PROJECTS), "token_groups": list(DESIGN_TOKENS.keys())}
    except (KeyboardInterrupt, EOFError):
        print(f"\n{c.yellow('Cancelled by user.')}")
        return 130

    elapsed = (time.perf_counter() - t0) * 1000
    if args.json:
        print(json.dumps(res, indent=2, default=str))
    else:
        print(format_report(res, elapsed, c))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
