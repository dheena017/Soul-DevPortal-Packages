"""Isolated public facade tests for a11y-audit."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient

from external import (
    ContrastRequest,
    audit_html,
    evaluate_contrast,
    router,
)


def test_facade_and_routes() -> None:
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    assert client.get("/api/a11y-audit/health").status_code == 200

    res = evaluate_contrast(ContrastRequest(foreground="#111827", background="#f9fafb"))
    assert res.passes_aaa is True

    resp = client.post(
        "/api/a11y-audit/contrast",
        json={"foreground": "#767676", "background": "#ffffff"},
    )
    assert resp.status_code == 200
    assert resp.json()["passes_aa"] is True

    suggest_resp = client.post(
        "/api/a11y-audit/contrast/suggest",
        json={"foreground": "#999999", "background": "#ffffff", "target_level": "AA"},
    )
    assert suggest_resp.status_code == 200
    assert suggest_resp.json()["suggested_ratio"] >= 4.5

    matrix_resp = client.post(
        "/api/a11y-audit/contrast/matrix",
        json={"colors": {"surface": "#ffffff", "ink": "#111827"}},
    )
    assert matrix_resp.status_code == 200
    assert matrix_resp.json()["total_pairs"] == 2
    assert matrix_resp.json()["passing_aa_count"] == 2

    html_resp = client.post(
        "/api/a11y-audit/audit-html",
        json={"html": '<button>Save</button><img src="a.png" alt="Logo">'},
    )
    assert html_resp.status_code == 200
    assert html_resp.json()["passed"] is True

    direct_html = audit_html('<img src="a.png">')
    assert direct_html.passed is False


def test_preview_runner() -> None:
    """Verify Preview/run_a11y_audit.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_a11y_audit.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_a11y_audit", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: a11y-audit")
