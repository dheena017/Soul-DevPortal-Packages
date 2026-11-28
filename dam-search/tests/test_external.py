"""Isolated public facade tests for dam-search."""

import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.testclient import TestClient

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import DamSQLiteIndex, MediaAssetRecord, MediaType, router


def test_facade_and_routes() -> None:
    idx = DamSQLiteIndex(":memory:")
    idx.upsert_asset(MediaAssetRecord(asset_id="x", title="Test", media_type=MediaType.VIDEO, embedding=[1.0, 0.0]))
    assert idx.stats().total_assets == 1

    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    r_up = client.post(
        "/api/dam-search/assets",
        json={"asset_id": "v1", "title": "Clip", "media_type": "video", "tags": ["4k"], "embedding": [0.8, 0.6]},
    )
    assert r_up.status_code == 200
    assert r_up.json()["total_assets"] >= 1

    r_search = client.post(
        "/api/dam-search/search",
        json={"query_embedding": [0.8, 0.6], "media_type": "video"},
    )
    assert r_search.status_code == 200
    assert r_search.json()[0]["asset_id"] == "v1"


def test_preview_runner() -> None:
    """Verify Preview/run_dam_search.py demo and health modes."""
    import importlib.util

    runner_path = Path(__file__).resolve().parent.parent / "Preview" / "run_dam_search.py"
    assert runner_path.is_file(), f"Missing Preview runner: {runner_path}"
    spec = importlib.util.spec_from_file_location("preview_runner_dam_search", runner_path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.main(["--demo", "--json"]) == 0
    assert mod.main(["--health", "--json"]) == 0
    assert mod.main(["--demo"]) == 0


if __name__ == "__main__":
    test_preview_runner()
    test_facade_and_routes()
    print("OK external: dam-search")
