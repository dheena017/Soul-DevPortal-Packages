"""Isolated public facade tests for pdf-decks."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import DeckRequest, HTMLCompileResult, SlideSpec, compile_deck_html, router


def test_facade_and_routes() -> None:
    res = compile_deck_html(DeckRequest(deck_title="Demo", slides=[SlideSpec(title="S1")]))
    assert isinstance(res, HTMLCompileResult)

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_sizes = client.get("/api/pdf-decks/page-sizes")
    assert r_sizes.status_code == 200
    assert "slide_16_9" in r_sizes.json()

    r_plan = client.post(
        "/api/pdf-decks/deck/plan",
        json={"deck_title": "Pitch", "slides": [{"title": "Cover"}]},
    )
    assert r_plan.status_code == 200
    assert r_plan.json()["slide_count"] == 1


def test_preview_runner() -> None:
    """Verify Preview/run_pdf_decks.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_pdf_decks.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_pdf_decks", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: pdf-decks")
