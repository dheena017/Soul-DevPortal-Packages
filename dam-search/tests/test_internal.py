"""Isolated internal unit tests for dam-search."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import DamSQLiteIndex, cosine_similarity
from internal.models import HybridSearchRequest, MediaAssetRecord, MediaType


def test_wal_and_hybrid_search() -> None:
    assert round(cosine_similarity([1.0, 0.0], [1.0, 0.0]), 4) == 1.0
    assert round(cosine_similarity([1.0, 0.0], [0.0, 1.0]), 4) == 0.0

    with tempfile.TemporaryDirectory() as tmp:
        idx = DamSQLiteIndex(str(Path(tmp) / "dam.sqlite3"))
        assert idx.stats().journal_mode.lower() == "wal"

        idx.upsert_asset(MediaAssetRecord(
            asset_id="a1", title="Hero Shot", media_type=MediaType.IMAGE,
            tags=["cyberpunk", "neon"], embedding=[0.9, 0.1, 0.0],
        ))
        idx.upsert_asset(MediaAssetRecord(
            asset_id="a2", title="Forest Ambience", media_type=MediaType.AUDIO,
            tags=["nature"], embedding=[0.1, 0.9, 0.0],
        ))

        hits = idx.search_hybrid(HybridSearchRequest(
            query_embedding=[1.0, 0.0, 0.0],
            required_tags=["cyberpunk"],
        ))
        assert len(hits) == 1
        assert hits[0].asset_id == "a1"
        assert hits[0].hybrid_score > 1.0
        idx.close()


if __name__ == "__main__":
    test_wal_and_hybrid_search()
    print("OK internal: dam-search")
