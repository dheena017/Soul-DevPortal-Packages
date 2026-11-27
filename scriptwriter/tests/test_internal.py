"""Isolated internal unit tests for scriptwriter."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import extract_shot_list, parse_fountain

SAMPLE_FOUNTAIN = """INT. STUDIO LAB - NIGHT

A single monitor glows in the dark.

MAYA
(whispering)
Did the render finish?

ALEX
Just now. Look at the shadows.

CUT TO:
"""


def test_parse_fountain() -> None:
    parsed = parse_fountain(SAMPLE_FOUNTAIN, title="Night Render")
    assert parsed.scene_count == 1
    assert parsed.character_names == ["MAYA", "ALEX"]
    types = [e.type for e in parsed.elements]
    assert "scene_heading" in types
    assert "parenthetical" in types
    assert "dialogue" in types
    assert "transition" in types


def test_extract_shot_list() -> None:
    parsed = parse_fountain(SAMPLE_FOUNTAIN)
    shots = extract_shot_list(parsed)
    assert len(shots) == 1
    assert shots[0].int_ext == "INT"
    assert shots[0].location == "STUDIO LAB"
    assert shots[0].time_of_day == "NIGHT"
    assert "Two-Shot" in shots[0].suggested_shot


if __name__ == "__main__":
    test_parse_fountain()
    test_extract_shot_list()
    print("OK internal: scriptwriter")
