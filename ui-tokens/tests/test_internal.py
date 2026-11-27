"""Isolated internal unit tests for ui-tokens."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import export_css_variables, merge_token_sets, resolve_token_set
from internal.models import DesignToken, TokenSet


def test_alias_resolution_and_css_export() -> None:
    token_set = TokenSet(
        name="brand",
        theme="light",
        tokens={
            "color.brand": DesignToken(name="color.brand", value="#2563eb", token_type="color"),
            "color.button.bg": DesignToken(
                name="color.button.bg", value="{color.brand}", token_type="color"
            ),
            "space.md": DesignToken(name="space.md", value="16px", token_type="spacing"),
        },
    )
    resolved = resolve_token_set(token_set)
    assert resolved.token_count == 3
    assert resolved.resolved["color.button.bg"].resolved_value == "#2563eb"

    css_out = export_css_variables(token_set)
    assert "--color-button-bg: #2563eb;" in css_out.css
    assert "--space-md: 16px;" in css_out.css


def test_cycle_detection() -> None:
    cyclic = TokenSet(
        tokens={
            "a": DesignToken(name="a", value="{b}"),
            "b": DesignToken(name="b", value="{a}"),
        }
    )
    try:
        resolve_token_set(cyclic)
        raise AssertionError("Expected ValueError on circular alias")
    except ValueError as exc:
        assert "Circular token alias" in str(exc)


def test_merge_token_sets() -> None:
    base = TokenSet(
        theme="light",
        tokens={"bg": DesignToken(name="bg", value="#ffffff")},
    )
    dark = TokenSet(
        theme="dark",
        tokens={"bg": DesignToken(name="bg", value="#0f172a")},
    )
    merged = merge_token_sets(base, dark)
    assert merged.theme == "dark"
    assert merged.tokens["bg"].value == "#0f172a"


if __name__ == "__main__":
    test_alias_resolution_and_css_export()
    test_cycle_detection()
    test_merge_token_sets()
    print("OK internal: ui-tokens")
