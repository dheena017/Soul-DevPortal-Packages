"""Isolated public facade tests for ui-tokens."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import DesignToken, TokenSet, resolve_token_set, router


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    health = client.get("/api/ui-tokens/health")
    assert health.status_code == 200
    assert health.json()["package"] == "ui-tokens"

    payload = TokenSet(
        name="app",
        theme="dark",
        tokens={
            "primary": DesignToken(name="primary", value="#38bdf8", token_type="color"),
            "accent": DesignToken(name="accent", value="{primary}", token_type="color"),
        },
    )
    direct = resolve_token_set(payload)
    assert direct.resolved["accent"].resolved_value == "#38bdf8"

    resp = client.post("/api/ui-tokens/export/css", json=payload.model_dump())
    assert resp.status_code == 200
    assert "--accent: #38bdf8;" in resp.json()["css"]


def test_preview_runner() -> None:
    """Verify Preview/run_ui_tokens.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_ui_tokens.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_ui_tokens", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: ui-tokens")
