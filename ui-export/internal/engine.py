"""Core UI tree to React TSX / HTML / Vue SFC code generator for ui-export."""

import html
import re
from typing import List
from .models import ExportedArtifact, ExportHealthStatus, ExportRequest, UINode

_VOID_TAGS = {"img", "input", "br", "hr", "meta", "link"}


def sanitize_component_name(name: str) -> str:
    """Convert arbitrary component name into a valid PascalCase identifier."""
    parts = re.findall(r"[a-zA-Z0-9]+", name)
    if not parts:
        return "GeneratedView"
    return "".join(p[0].upper() + p[1:] for p in parts)


def _render_node(node: UINode, target: str, indent: int) -> str:
    pad = "  " * indent
    tag = re.sub(r"[^a-zA-Z0-9_-]", "", node.tag) or "div"
    attrs: List[str] = []

    if node.id:
        attrs.append(f'id="{html.escape(node.id, quote=True)}"')
    if node.class_names:
        class_attr = "className" if target == "react-tsx" else "class"
        classes = " ".join(node.class_names)
        attrs.append(f'{class_attr}="{html.escape(classes, quote=True)}"')
    for k, v in sorted(node.props.items()):
        attrs.append(f'{k}="{html.escape(v, quote=True)}"')

    attr_str = (" " + " ".join(attrs)) if attrs else ""
    if tag.lower() in _VOID_TAGS and not node.children and not node.text:
        return f"{pad}<{tag}{attr_str} />"

    inner_parts: List[str] = []
    if node.text:
        inner_parts.append(f"{'  ' * (indent + 1)}{html.escape(node.text)}")
    for child in node.children:
        inner_parts.append(_render_node(child, target, indent + 1))

    if not inner_parts:
        return f"{pad}<{tag}{attr_str}></{tag}>"
    body = "\n".join(inner_parts)
    return f"{pad}<{tag}{attr_str}>\n{body}\n{pad}</{tag}>"


def generate_ui_code(req: ExportRequest) -> ExportedArtifact:
    """Generate formatted component code from a UINode tree."""
    comp_name = sanitize_component_name(req.component_name)
    if req.target == "react-tsx":
        jsx = _render_node(req.root, "react-tsx", 2)
        code = (
            "import React from 'react';\n\n"
            f"export function {comp_name}(): JSX.Element {{\n"
            "  return (\n"
            f"{jsx}\n"
            "  );\n"
            "}\n"
        )
        ext = ".tsx"
    elif req.target == "vue-sfc":
        tpl = _render_node(req.root, "vue-sfc", 1)
        code = f"<template>\n{tpl}\n</template>\n\n<script setup lang=\"ts\">\n// {comp_name}\n</script>\n"
        ext = ".vue"
    else:
        body = _render_node(req.root, "html-css", 2)
        style_block = (
            "  <style>\n    * { box-sizing: border-box; }\n  </style>\n"
            if req.include_styles
            else ""
        )
        code = (
            "<!DOCTYPE html>\n"
            "<html lang=\"en\">\n"
            "<head>\n"
            f"  <title>{html.escape(comp_name)}</title>\n"
            f"{style_block}"
            "</head>\n"
            "<body>\n"
            f"{body}\n"
            "</body>\n"
            "</html>\n"
        )
        ext = ".html"

    return ExportedArtifact(
        component_name=comp_name,
        target=req.target,
        file_extension=ext,
        code=code,
        line_count=len(code.splitlines()),
    )


def get_health() -> ExportHealthStatus:
    """Return service health metadata for ui-export."""
    return ExportHealthStatus()
