"""Isolated internal unit tests for core."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import build_capability_report, probe_modules
from internal.sqlite_wal import configure_sqlite_wal, has_ffmpeg


def test_probe_modules_returns_dict() -> None:
    engines = probe_modules(["json", "sqlite3"])
    assert engines == {"json": True, "sqlite3": True}


def test_capability_report() -> None:
    report = build_capability_report()
    assert report.package == "core"
    assert report.domain == "0. Core Foundation"


def test_sqlite_wal_and_ffmpeg_check() -> None:
    assert isinstance(has_ffmpeg(), bool)
    with tempfile.TemporaryDirectory() as tmp:
        mode = configure_sqlite_wal(Path(tmp) / "test.db")
        assert mode.lower() == "wal"


if __name__ == "__main__":
    test_probe_modules_returns_dict()
    test_capability_report()
    test_sqlite_wal_and_ffmpeg_check()
    print("OK internal: core")
