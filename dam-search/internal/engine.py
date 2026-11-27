"""Core SQLite WAL + cosine-similarity hybrid tag/semantic search engine for dam-search."""

import json
import math
import sqlite3
from typing import List

from .models import (
    HybridSearchRequest,
    MediaAssetRecord,
    MediaType,
    SQLiteIndexStats,
    ScoredAssetResult,
)


def cosine_similarity(a: List[float], b: List[float]) -> float:
    """Compute exact cosine similarity between two equal-length vectors."""
    if len(a) != len(b):
        raise ValueError(f"Embedding dimension mismatch: {len(a)} vs {len(b)}")
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


class DamSQLiteIndex:
    """SQLite WAL-backed asset store with hybrid tag + vector cosine-similarity scoring."""

    def __init__(self, db_path: str = ":memory:") -> None:
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._conn.execute("PRAGMA journal_mode=WAL;")
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS assets (
                asset_id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                media_type TEXT NOT NULL,
                tags_json TEXT NOT NULL,
                embedding_json TEXT NOT NULL,
                width INTEGER,
                height INTEGER,
                duration_sec REAL
            )
            """
        )
        self._conn.commit()

    def upsert_asset(self, asset: MediaAssetRecord) -> None:
        self._conn.execute(
            """
            INSERT INTO assets (asset_id, title, media_type, tags_json, embedding_json, width, height, duration_sec)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(asset_id) DO UPDATE SET
                title=excluded.title,
                media_type=excluded.media_type,
                tags_json=excluded.tags_json,
                embedding_json=excluded.embedding_json,
                width=excluded.width,
                height=excluded.height,
                duration_sec=excluded.duration_sec
            """,
            (
                asset.asset_id,
                asset.title,
                asset.media_type.value,
                json.dumps([t.lower() for t in asset.tags]),
                json.dumps(asset.embedding),
                asset.width,
                asset.height,
                asset.duration_sec,
            ),
        )
        self._conn.commit()

    def search_hybrid(self, req: HybridSearchRequest) -> List[ScoredAssetResult]:
        sql = "SELECT asset_id, title, media_type, tags_json, embedding_json FROM assets"
        params: List[object] = []
        if req.media_type is not None:
            sql += " WHERE media_type = ?"
            params.append(req.media_type.value)

        req_tags = {t.lower() for t in req.required_tags}
        results: List[ScoredAssetResult] = []
        for asset_id, title, mtype, tags_json, emb_json in self._conn.execute(sql, params):
            tags: List[str] = json.loads(tags_json)
            emb: List[float] = json.loads(emb_json)
            sim = cosine_similarity(req.query_embedding, emb)
            overlap = len(req_tags.intersection(tags)) if req_tags else 0
            if req_tags and overlap == 0:
                continue
            hybrid = sim + (overlap * req.tag_boost)
            results.append(
                ScoredAssetResult(
                    asset_id=asset_id,
                    title=title,
                    media_type=MediaType(mtype),
                    tags=tags,
                    cosine_similarity=round(sim, 4),
                    tag_overlap_count=overlap,
                    hybrid_score=round(hybrid, 4),
                )
            )

        results.sort(key=lambda r: r.hybrid_score, reverse=True)
        return results[: req.top_k]

    def stats(self) -> SQLiteIndexStats:
        count = self._conn.execute("SELECT COUNT(*) FROM assets").fetchone()[0]
        mode = self._conn.execute("PRAGMA journal_mode;").fetchone()[0]
        return SQLiteIndexStats(total_assets=int(count), journal_mode=str(mode))

    def close(self) -> None:
        self._conn.close()


DEFAULT_INDEX = DamSQLiteIndex(":memory:")
