"""Isolated internal unit tests for ui-export."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import generate_ui_code
from internal.models import ExportRequest, UINode


def test_generate_react_tsx() -> None:
    req = ExportRequest(
        component_name="hero-banner",
        target="react-tsx",
        root=UINode(
            tag="section",
            class_names=["hero", "p-8"],
            children=[UINode(tag="h1", text="Welcome <Dev>")],
        ),
    )
    art = generate_ui_code(req)
    assert art.component_name == "HeroBanner"
    assert art.file_extension == ".tsx"
    assert 'className="hero p-8"' in art.code
    assert "Welcome &lt;Dev&gt;" in art.code


def test_generate_vue_and_html() -> None:
    node = UINode(tag="div", class_names=["card"], text="Hello")
    vue = generate_ui_code(ExportRequest(component_name="Card", target="vue-sfc", root=node))
    assert vue.file_extension == ".vue"
    assert "<template>" in vue.code
    assert 'class="card"' in vue.code

    html_art = generate_ui_code(ExportRequest(component_name="Card", target="html-css", root=node))
    assert html_art.file_extension == ".html"
    assert "<!DOCTYPE html>" in html_art.code


if __name__ == "__main__":
    test_generate_react_tsx()
    test_generate_vue_and_html()
    print("OK internal: ui-export")
