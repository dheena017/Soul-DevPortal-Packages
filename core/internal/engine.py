"""Canonical module prober & shared core engine for @workspace/core."""

from __future__ import annotations

import importlib.util
from typing import Dict, Iterable, List
from .models import CapabilityReport


def probe_modules(modules: Iterable[str]) -> Dict[str, bool]:
    """Return installation status for a list of Python module names."""
    return {
        mod: importlib.util.find_spec(mod.split("[")[0].replace("-", "_")) is not None
        for mod in modules
    }


def build_capability_report(
    package: str = "core",
    domain: str = "0. Core Foundation",
    modules: Iterable[str] = ("fastapi", "uvicorn", "sqlalchemy", "aiosqlite", "alembic", "httpx"),
    local_models: List[str] | None = None,
    cloud_apis: List[str] | None = None,
) -> CapabilityReport:
    return CapabilityReport(
        package=package,
        domain=domain,
        available_engines=probe_modules(modules),
        local_models=local_models or [],
        cloud_apis=cloud_apis or [],
    )
