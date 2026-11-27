"""Isolated internal unit tests for frame-review."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import FrameCommentStore, frame_to_timecode, timecode_to_frame
from internal.models import FrameCommentCreate, FrameCommentUpdate


def test_timecode_roundtrip() -> None:
    res = frame_to_timecode(1440, fps=24.0)
    assert res.timecode == "00:01:00:00"
    back = timecode_to_frame(res.timecode, fps=24.0)
    assert back.frame_index == 1440

    df_res = frame_to_timecode(1800, fps=29.97, drop_frame=True)
    assert ";" in df_res.timecode
    df_back = timecode_to_frame(df_res.timecode, fps=29.97, drop_frame=True)
    assert df_back.frame_index == 1800


def test_sqlite_wal_store() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        store = FrameCommentStore(Path(tmp) / "review.db")
        c = store.create_comment(
            FrameCommentCreate(asset_id="clip_1", frame_index=48, fps=24.0, author="dheen", body="Fix edge")
        )
        assert c.timecode == "00:00:02:00"
        assert c.status == "open"

        items = store.list_comments("clip_1")
        assert len(items) == 1

        updated = store.update_comment(c.id, FrameCommentUpdate(status="resolved"))
        assert updated is not None and updated.status == "resolved"
        assert store.delete_comment(c.id) is True
        store.close()


if __name__ == "__main__":
    test_timecode_roundtrip()
    test_sqlite_wal_store()
    print("OK internal: frame-review")
