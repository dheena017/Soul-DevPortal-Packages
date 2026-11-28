"""Interactive, demo, and CLI runner for @workspace/runner."""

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

from external import find_next_free_port, is_port_in_use  # noqa: E402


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
    def dim(self, t: str) -> str: return self._c("90", t)
    def bold(self, t: str) -> str: return self._c("1", t)


def _use_color(no_color: bool, as_json: bool) -> bool:
    return not (no_color or as_json or os.environ.get("NO_COLOR")) and sys.stdout.isatty()


def _probe_port(port: int) -> dict[str, Any]:
    in_use = is_port_in_use(port)
    next_free = find_next_free_port(port, max_attempts=10)
    return {"package": "runner", "checked_port": port, "in_use": in_use, "next_free_port": next_free}


def run_demo() -> dict[str, Any]:
    return _probe_port(8000)


def collect_interactive_input(c: _Ansi) -> int:
    print(c.bold(c.cyan("=== @workspace/runner — Port & Supervisor Probe ===")))
    while True:
        raw = input(f"{c.cyan('Port to check')} {c.yellow('[8000]')}: ").strip() or "8000"
        try:
            port = int(raw)
            if 1 <= port <= 65535:
                return port
        except ValueError:
            pass
        print("  Enter a valid TCP port (1-65535).")


def format_report(data: dict[str, Any], elapsed_ms: float, c: _Ansi) -> str:
    state = c.yellow("IN USE") if data["in_use"] else c.green("FREE")
    return "\n".join([
        "",
        c.bold(c.cyan("=== Runner Port Report ===")),
        f"{c.dim('Status    :')} {c.green('[OK]')}",
        f"{c.dim('Port      :')} {data['checked_port']} ({state})",
        f"{c.dim('Next Free :')} {data['next_free_port']}",
        f"{c.dim('Elapsed   :')} {elapsed_ms:.2f}ms",
    ])


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Inspect ports & process supervision via @workspace/runner.")
    p.add_argument("--demo", action="store_true", help="Run built-in port probe demo.")
    p.add_argument("--health", action="store_true", help="Print runner health.")
    p.add_argument("--port", type=int, help="TCP port to check.")
    p.add_argument("--input-json", help="JSON string or @file.json.")
    p.add_argument("--json", action="store_true", help="Output as JSON.")
    p.add_argument("--no-color", action="store_true", help="Disable ANSI colors.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    c = _Ansi(_use_color(args.no_color, args.json))
    t0 = time.perf_counter()
    try:
        if args.health or args.demo:
            res = run_demo()
        elif args.input_json:
            raw = Path(args.input_json[1:]).read_text(encoding="utf-8") if args.input_json.startswith("@") else args.input_json
            res = _probe_port(int(json.loads(raw).get("port", 8000)))
        elif args.port is not None:
            res = _probe_port(args.port)
        else:
            res = _probe_port(collect_interactive_input(c))
    except (KeyboardInterrupt, EOFError):
        print(f"\n{c.yellow('Cancelled by user.')}")
        return 130

    elapsed = (time.perf_counter() - t0) * 1000
    print(json.dumps(res, indent=2) if args.json else format_report(res, elapsed, c))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
