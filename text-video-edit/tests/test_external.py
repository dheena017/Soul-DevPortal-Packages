"""Isolated public facade tests for text-video-edit."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from fastapi import FastAPI
from fastapi.testclient import TestClient
from external import TranscriptEditRequest, WordToken, router


def test_facade_and_routes() -> None:
    assert router.prefix == "/api/text-video-edit"
    app = FastAPI()
    app.include_router(router)
    client = TestClient(app)

    req = TranscriptEditRequest(
        original_words=[
            WordToken(word="We", start_sec=0.0, end_sec=0.3),
            WordToken(word="like", start_sec=0.4, end_sec=0.8),
            WordToken(word="ship", start_sec=0.9, end_sec=1.3),
            WordToken(word="fast", start_sec=1.4, end_sec=1.8),
        ],
        edited_text="We ship fast",
        padding_sec=0.0,
        min_gap_merge_sec=0.0,
    )
    resp = client.post("/api/text-video-edit/diff-edl", json=req.model_dump())
    assert resp.status_code == 200
    body = resp.json()
    assert len(body["kept_ranges"]) == 2
    assert "select=" in body["ffmpeg_select_filter"]


if __name__ == "__main__":
    test_facade_and_routes()
    print("OK external: text-video-edit")
