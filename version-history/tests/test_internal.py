"""Isolated internal unit tests for version-history."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import VersionHistoryStore, bump_semver, diff_snapshots
from internal.models import CreateSnapshotRequest


def test_semver_and_diff() -> None:
    res = bump_semver("1.2.3", "minor")
    assert res.next_version == "1.3.0"

    diff = diff_snapshots({"fps": 24, "tracks": {"a": 1}}, {"fps": 30, "tracks": {"a": 1, "b": 2}})
    assert diff.total_changes == 2
    paths = {i.path: i.kind for i in diff.items}
    assert paths["fps"] == "changed"
    assert paths["tracks.b"] == "added"


def test_version_store() -> None:
    store = VersionHistoryStore()
    s1 = store.create_snapshot(
        CreateSnapshotRequest(project_id="proj_1", author="dheen", message="init", payload={"v": 1})
    )
    s2 = store.create_snapshot(
        CreateSnapshotRequest(project_id="proj_1", author="dheen", message="edit", payload={"v": 2})
    )
    assert s1.version == "0.1.0"
    assert s2.version == "0.1.1"
    assert s2.parent_id == s1.snapshot_id


if __name__ == "__main__":
    test_semver_and_diff()
    test_version_store()
    print("OK internal: version-history")
