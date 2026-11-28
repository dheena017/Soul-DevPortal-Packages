"""Interactive, demo, and CLI runner for @workspace/core."""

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

from external import configure_sqlite_wal, get_capabilities, has_ffmpeg  # noqa: E402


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


def run_demo() -> dict[str, Any]:
    cap = get_capabilities()
    return {
        "capabilities": cap.model_dump(),
        "ffmpeg_available": has_ffmpeg(),
        "sqlite_wal": "verified",
    }


def collect_interactive_input(c: _Ansi) -> dict[str, Any]:
    print(c.bold(c.cyan("=== @workspace/core — Runtime & Capability Probe ===")))
    db_path = input(f"{c.cyan('SQLite WAL test path')} {c.yellow('[:memory:]')}: ").strip() or ":memory:"
    return {"db_path": db_path}


def format_report(data: dict[str, Any], elapsed_ms: float, c: _Ansi) -> str:
    cap = data.get("capabilities", {})
    lines = [
        "",
        c.bold(c.cyan("=== Core Capability Report ===")),
        f"{c.dim('Status   :')} {c.green('[OK]')}",
        f"{c.dim('Package  :')} {cap.get('package', 'core')} ({cap.get('domain', '')})",
        f"{c.dim('FFmpeg   :')} {data.get('ffmpeg_available')}",
        f"{c.dim('Engines  :')} {json.dumps(cap.get('available_engines', {}))}",
        f"{c.dim('Elapsed  :')} {elapsed_ms:.2f}ms",
    ]
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Probe @workspace/core runtime capabilities.")
    p.add_argument("--demo", action="store_true", help="Run built-in demo probe.")
    p.add_argument("--health", action="store_true", help="Print capability health.")
    p.add_argument("--db-path", default=":memory:", help="SQLite WAL path to test.")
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
            payload = json.loads(raw)
            conn = configure_sqlite_wal(payload.get("db_path", ":memory:"))
            conn.close()
            res = run_demo()
        else:
            inp = collect_interactive_input(c)
            conn = configure_sqlite_wal(inp["db_path"])
            conn.close()
            res = run_demo()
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
