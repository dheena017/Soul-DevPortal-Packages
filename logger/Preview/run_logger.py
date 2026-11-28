"""Interactive, demo, and CLI runner for @workspace/logger."""

from __future__ import annotations

import argparse
import json
import logging
import os
import sys
import time
from pathlib import Path
from typing import Optional

PKG_ROOT = Path(__file__).resolve().parent.parent
if str(PKG_ROOT) not in sys.path:
    sys.path.insert(0, str(PKG_ROOT))

from external import (  # noqa: E402
    Colors,
    get_logger,
    log_ai_call,
    log_db_query,
    render_box,
    setup_colored_logging,
    setup_json_logging,
)

LEVEL_MAP = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
    "CRITICAL": logging.CRITICAL,
}


def _prompt(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    val = input(f"{label}{suffix}: ").strip()
    return val or default


def _prompt_choice(label: str, choices: tuple[str, ...], default: str) -> str:
    opts = "/".join(choices)
    while True:
        val = input(f"{label} ({opts}) [{default}]: ").strip().lower() or default
        if val in choices:
            return val
        print(f"  Invalid choice. Pick one of: {opts}")


def _prompt_float(label: str, default: float) -> float:
    while True:
        raw = input(f"{label} [{default}]: ").strip()
        if not raw:
            return default
        try:
            return float(raw)
        except ValueError:
            print("  Please enter a valid number.")


def _prompt_optional_int(label: str) -> Optional[int]:
    while True:
        raw = input(f"{label} (optional): ").strip()
        if not raw:
            return None
        try:
            return int(raw)
        except ValueError:
            print("  Please enter a valid integer.")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Run @workspace/logger interactively or in demo mode.")
    p.add_argument("--demo", action="store_true", help="Run built-in logging & telemetry demo.")
    p.add_argument("--health", action="store_true", help="Print logger health summary.")
    p.add_argument("--mode", choices=["app", "json", "ai", "db", "banner"], help="Logger mode.")
    p.add_argument("--scope", default="BACKEND", help="Log scope tag.")
    p.add_argument("--level", default="INFO", choices=list(LEVEL_MAP.keys()), help="Log level.")
    p.add_argument("--logger-name", default="workspace.app", help="Logger name.")
    p.add_argument("--message", default="", help="Log message or banner text.")
    p.add_argument("--title", default="Workspace Logger", help="Banner title.")
    p.add_argument("--model", default="gemini-2.5-flash", help="AI model name.")
    p.add_argument("--duration-ms", type=float, default=42.0, help="Duration in ms.")
    p.add_argument("--query", default="SELECT 1", help="SQL query.")
    p.add_argument("--input-json", help="JSON string or @file.json.")
    p.add_argument("--json", action="store_true", help="Output summary as JSON.")
    p.add_argument("--no-color", action="store_true", help="Disable ANSI colors.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if os.name == "nt" and not (args.no_color or args.json):
        os.system("")
    t0 = time.perf_counter()

    try:
        if args.health:
            out = {"package": "logger", "status": "ok", "modes": ["app", "json", "ai", "db", "banner"]}
            print(json.dumps(out, indent=2) if args.json else f"[OK] @workspace/logger ready (modes: {', '.join(out['modes'])})")
            return 0

        if args.demo:
            if not args.json:
                setup_colored_logging(level=logging.INFO, scope="DEMO")
                get_logger("workspace.api").info("Demo server started on port 8000")
                log_ai_call("gemini-2.5-flash", prompt_tokens=120, completion_tokens=64, duration_ms=145.0, status="OK")
                log_db_query("SELECT id, name FROM projects LIMIT 10", duration_ms=12.4, rows=10, db_name="sqlite")
                print(render_box("Logger Demo", ["All 5-column, AI, and DB loggers operational"], border_color=Colors.BRIGHT_CYAN))
            else:
                print(json.dumps({"package": "logger", "demo": "ok", "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2)}, indent=2))
            return 0

        if args.input_json:
            raw = Path(args.input_json[1:]).read_text(encoding="utf-8") if args.input_json.startswith("@") else args.input_json
            payload = json.loads(raw)
            mode = payload.get("mode", "app")
            scope = payload.get("scope", "BACKEND")
            level = str(payload.get("level", "INFO")).upper()
            message = payload.get("message", "JSON input log event")
        elif args.mode is None:
            print("=== Workspace Logger Runner ===")
            mode = _prompt_choice("Mode", ("app", "json", "ai", "db", "banner"), "app")
            scope = _prompt("Scope", "BACKEND")
            level = _prompt_choice("Level", ("debug", "info", "warning", "error", "critical"), "info").upper() if mode in {"app", "json"} else "INFO"
            message = _prompt("Message", "Service initialized successfully") if mode in {"app", "json", "banner"} else ""
        else:
            mode, scope, level, message = args.mode, args.scope, args.level, args.message or "Log event emitted"

        if mode == "json":
            setup_json_logging(level=LEVEL_MAP[level], scope=scope)
            get_logger(args.logger_name).log(LEVEL_MAP[level], message)
        elif mode == "ai":
            setup_colored_logging(level=logging.INFO, scope=scope)
            log_ai_call(model=args.model, duration_ms=args.duration_ms, status="OK")
        elif mode == "db":
            setup_colored_logging(level=logging.INFO, scope=scope)
            log_db_query(query=args.query, duration_ms=args.duration_ms, db_name="sqlite")
        elif mode == "banner":
            print(render_box(args.title, [message], border_color=Colors.BRIGHT_CYAN))
        else:
            setup_colored_logging(level=LEVEL_MAP[level], scope=scope)
            get_logger(args.logger_name).log(LEVEL_MAP[level], message)
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled by user.")
        return 130

    if args.json:
        print(json.dumps({"package": "logger", "mode": mode, "status": "ok"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
