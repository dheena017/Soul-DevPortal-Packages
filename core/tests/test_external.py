"""Isolated public facade tests for core."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from external import CapabilityReport, get_capabilities, router


def test_facade_exports() -> None:
    report = get_capabilities()
    assert isinstance(report, CapabilityReport)
    assert router.prefix == "/api/core"


if __name__ == "__main__":
    test_facade_exports()
    print("OK external: core")
