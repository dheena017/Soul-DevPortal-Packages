"""Isolated internal unit tests for a11y-audit."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    audit_dom_nodes,
    audit_html,
    evaluate_contrast,
    evaluate_contrast_matrix,
    relative_luminance,
    suggest_accessible_color,
)
from internal.models import (
    ContrastMatrixRequest,
    ContrastRequest,
    ContrastSuggestRequest,
    DomNodeCheck,
)


def test_wcag_luminance_and_contrast() -> None:
    assert abs(relative_luminance("#000000") - 0.0) < 1e-6
    assert abs(relative_luminance("#ffffff") - 1.0) < 1e-6

    bw = evaluate_contrast(ContrastRequest(foreground="#000000", background="#ffffff"))
    assert bw.contrast_ratio == 21.0
    assert bw.passes_aa is True
    assert bw.passes_aaa is True
    assert bw.level == "AAA"

    low = evaluate_contrast(ContrastRequest(foreground="#999999", background="#ffffff"))
    assert low.contrast_ratio < 4.5
    assert low.passes_aa is False
    assert low.level == "FAIL"


def test_suggest_accessible_color_and_matrix() -> None:
    fixed = suggest_accessible_color(
        ContrastSuggestRequest(foreground="#999999", background="#ffffff", target_level="AA")
    )
    assert fixed.changed is True
    assert fixed.suggested_ratio >= 4.5

    already_ok = suggest_accessible_color(
        ContrastSuggestRequest(foreground="#111827", background="#ffffff", target_level="AA")
    )
    assert already_ok.changed is False
    assert already_ok.suggested_foreground == "#111827"

    matrix = evaluate_contrast_matrix(
        ContrastMatrixRequest(
            colors={"bg": "#ffffff", "text": "#111827", "muted": "#999999"}
        )
    )
    assert matrix.total_pairs == 6
    assert matrix.passing_aa_count >= 2


def test_dom_audit_and_html_audit() -> None:
    report = audit_dom_nodes(
        [
            DomNodeCheck(node_id="btn-1", tag="button", text=""),
            DomNodeCheck(node_id="inp-1", tag="input", aria_label="Email", tab_index=2),
            DomNodeCheck(
                node_id="txt-1",
                tag="p",
                foreground="#aaaaaa",
                background="#ffffff",
            ),
            DomNodeCheck(node_id="img-1", tag="img"),
            DomNodeCheck(node_id="h1-1", tag="h1", text="Title"),
            DomNodeCheck(node_id="h3-1", tag="h3", text="Skipped"),
            DomNodeCheck(node_id="dup", tag="button", text="A"),
            DomNodeCheck(node_id="dup", tag="button", text="B", aria_hidden=True),
        ]
    )
    assert report.passed is False
    rule_ids = {v.rule_id for v in report.violations}
    assert rule_ids == {
        "accessible-name",
        "no-positive-tabindex",
        "color-contrast",
        "img-alt",
        "heading-order",
        "duplicate-id",
        "aria-hidden-focus",
    }
    contrast_violation = next(v for v in report.violations if v.rule_id == "color-contrast")
    assert contrast_violation.suggestion is not None

    html_report = audit_html(
        '<main><h1>Hello</h1><h3>Sub</h3><img src="x.png"><button style="color:#aaa;background-color:#fff"></button></main>'
    )
    assert html_report.passed is False
    html_rules = {v.rule_id for v in html_report.violations}
    assert {"heading-order", "img-alt", "accessible-name", "color-contrast"}.issubset(html_rules)


if __name__ == "__main__":
    test_wcag_luminance_and_contrast()
    test_suggest_accessible_color_and_matrix()
    test_dom_audit_and_html_audit()
    print("OK internal: a11y-audit")
