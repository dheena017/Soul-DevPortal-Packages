"""Core WCAG 2.1 luminance, contrast ratio, color suggestion, and DOM/HTML accessibility audit engine."""

from html.parser import HTMLParser
import re
from typing import Dict, List, Optional, Tuple
from .models import (
    A11yAuditReport,
    A11yHealthStatus,
    A11yViolation,
    ContrastMatrixEntry,
    ContrastMatrixRequest,
    ContrastMatrixResult,
    ContrastRequest,
    ContrastResult,
    ContrastSuggestRequest,
    ContrastSuggestResult,
    DomNodeCheck,
    WcagLevel,
)

_HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
_INTERACTIVE_TAGS = {"button", "a", "input", "select", "textarea"}
_HEADING_TAGS = {"h1": 1, "h2": 2, "h3": 3, "h4": 4, "h5": 5, "h6": 6}


def parse_hex_rgb(hex_color: str) -> Tuple[int, int, int]:
    """Parse a #RGB or #RRGGBB hex string into (R, G, B) integers in 0..255."""
    match = _HEX_RE.match(hex_color.strip())
    if not match:
        raise ValueError(f"Invalid hex color: '{hex_color}'")
    raw = match.group(1)
    if len(raw) == 3:
        raw = "".join(ch * 2 for ch in raw)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def _rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{max(0, min(255, r)):02x}{max(0, min(255, g)):02x}{max(0, min(255, b)):02x}"


def _linearize_channel(channel_255: int) -> float:
    c = channel_255 / 255.0
    if c <= 0.03928:
        return c / 12.92
    return ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color: str) -> float:
    """Compute WCAG 2.1 relative luminance in [0.0, 1.0]."""
    r, g, b = parse_hex_rgb(hex_color)
    return (
        0.2126 * _linearize_channel(r)
        + 0.7152 * _linearize_channel(g)
        + 0.0722 * _linearize_channel(b)
    )


def _contrast_from_luminance(l1: float, l2: float) -> float:
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return round((lighter + 0.05) / (darker + 0.05), 2)


def evaluate_contrast(req: ContrastRequest) -> ContrastResult:
    """Calculate WCAG 2.1 contrast ratio and AA/AAA compliance."""
    l_fg = relative_luminance(req.foreground)
    l_bg = relative_luminance(req.background)
    ratio = _contrast_from_luminance(l_fg, l_bg)

    aa_threshold = 3.0 if req.large_text else 4.5
    aaa_threshold = 4.5 if req.large_text else 7.0
    passes_aa = ratio >= aa_threshold
    passes_aaa = ratio >= aaa_threshold
    level: WcagLevel = "AAA" if passes_aaa else ("AA" if passes_aa else "FAIL")

    return ContrastResult(
        foreground=req.foreground,
        background=req.background,
        foreground_luminance=round(l_fg, 4),
        background_luminance=round(l_bg, 4),
        contrast_ratio=ratio,
        passes_aa=passes_aa,
        passes_aaa=passes_aaa,
        level=level,
    )


def suggest_accessible_color(req: ContrastSuggestRequest) -> ContrastSuggestResult:
    """Find the closest accessible foreground hex color against background by adjusting brightness."""
    current = evaluate_contrast(
        ContrastRequest(
            foreground=req.foreground,
            background=req.background,
            large_text=req.large_text,
        )
    )
    target_ratio = (
        (4.5 if req.large_text else 7.0)
        if req.target_level == "AAA"
        else (3.0 if req.large_text else 4.5)
    )
    if current.contrast_ratio >= target_ratio:
        return ContrastSuggestResult(
            original_foreground=req.foreground,
            suggested_foreground=req.foreground,
            background=req.background,
            original_ratio=current.contrast_ratio,
            suggested_ratio=current.contrast_ratio,
            target_level=req.target_level,
            changed=False,
        )

    r, g, b = parse_hex_rgb(req.foreground)
    l_bg = relative_luminance(req.background)
    # Darken toward #000000 on light backgrounds, lighten toward #ffffff on dark backgrounds.
    target_rgb = (0, 0, 0) if l_bg >= 0.179 else (255, 255, 255)

    best_hex = _rgb_to_hex(*target_rgb)
    best_ratio = _contrast_from_luminance(relative_luminance(best_hex), l_bg)

    low, high = 0.0, 1.0
    for _ in range(20):
        mid = (low + high) / 2.0
        cand_rgb = (
            round(r + (target_rgb[0] - r) * mid),
            round(g + (target_rgb[1] - g) * mid),
            round(b + (target_rgb[2] - b) * mid),
        )
        cand_hex = _rgb_to_hex(*cand_rgb)
        cand_ratio = _contrast_from_luminance(relative_luminance(cand_hex), l_bg)
        if cand_ratio >= target_ratio:
            best_hex = cand_hex
            best_ratio = cand_ratio
            high = mid
        else:
            low = mid

    return ContrastSuggestResult(
        original_foreground=req.foreground,
        suggested_foreground=best_hex,
        background=req.background,
        original_ratio=current.contrast_ratio,
        suggested_ratio=best_ratio,
        target_level=req.target_level,
        changed=True,
    )


def evaluate_contrast_matrix(req: ContrastMatrixRequest) -> ContrastMatrixResult:
    """Evaluate all ordered foreground/background pairs in a named color palette."""
    entries: List[ContrastMatrixEntry] = []
    passing_aa = 0
    passing_aaa = 0

    items = list(req.colors.items())
    for fg_name, fg_hex in items:
        for bg_name, bg_hex in items:
            if fg_name == bg_name:
                continue
            res = evaluate_contrast(
                ContrastRequest(
                    foreground=fg_hex,
                    background=bg_hex,
                    large_text=req.large_text,
                )
            )
            if res.passes_aa:
                passing_aa += 1
            if res.passes_aaa:
                passing_aaa += 1
            entries.append(
                ContrastMatrixEntry(
                    foreground_name=fg_name,
                    background_name=bg_name,
                    foreground=fg_hex,
                    background=bg_hex,
                    contrast_ratio=res.contrast_ratio,
                    passes_aa=res.passes_aa,
                    passes_aaa=res.passes_aaa,
                    level=res.level,
                )
            )

    return ContrastMatrixResult(
        total_pairs=len(entries),
        passing_aa_count=passing_aa,
        passing_aaa_count=passing_aaa,
        entries=entries,
    )


def audit_dom_nodes(nodes: List[DomNodeCheck]) -> A11yAuditReport:
    """Run WCAG 2.1 checks across a list of DOM node descriptors."""
    violations: List[A11yViolation] = []
    checks = 0
    seen_ids: Dict[str, int] = {}
    last_heading_level: Optional[int] = None

    for node in nodes:
        tag = node.tag.lower()
        seen_ids[node.node_id] = seen_ids.get(node.node_id, 0) + 1
        if seen_ids[node.node_id] == 2:
            checks += 1
            violations.append(
                A11yViolation(
                    rule_id="duplicate-id",
                    severity="serious",
                    node_id=node.node_id,
                    wcag_criterion="4.1.1 Parsing",
                    message=f"Duplicate node_id '{node.node_id}' found in DOM.",
                    suggestion="Ensure every element ID is unique within the document.",
                )
            )

        is_interactive = tag in _INTERACTIVE_TAGS or node.role in {"button", "link", "textbox"}
        if is_interactive:
            checks += 1
            has_label = bool((node.aria_label or "").strip() or (node.text or "").strip())
            if not has_label:
                violations.append(
                    A11yViolation(
                        rule_id="accessible-name",
                        severity="critical",
                        node_id=node.node_id,
                        wcag_criterion="4.1.2 Name, Role, Value",
                        message=f"Interactive <{tag}> lacks aria_label or visible text.",
                        suggestion="Add a descriptive aria_label or visible text content.",
                    )
                )

        if node.aria_hidden and is_interactive and node.tab_index != -1:
            checks += 1
            violations.append(
                A11yViolation(
                    rule_id="aria-hidden-focus",
                    severity="serious",
                    node_id=node.node_id,
                    wcag_criterion="4.1.2 Name, Role, Value",
                    message=f"Focusable <{tag}> has aria_hidden=True.",
                    suggestion="Remove aria-hidden or set tab_index=-1 on hidden elements.",
                )
            )

        if (tag == "img" or node.role == "img") and not node.aria_hidden and node.role not in {"presentation", "none"}:
            checks += 1
            has_alt = node.alt is not None and bool(node.alt.strip() or node.alt == "")
            has_aria = bool((node.aria_label or "").strip())
            if not has_alt and not has_aria:
                violations.append(
                    A11yViolation(
                        rule_id="img-alt",
                        severity="critical",
                        node_id=node.node_id,
                        wcag_criterion="1.1.1 Non-text Content",
                        message="Image element is missing alt text or aria_label.",
                        suggestion='Add descriptive alt text, or alt="" for decorative images.',
                    )
                )

        if tag in _HEADING_TAGS:
            checks += 1
            level = _HEADING_TAGS[tag]
            if last_heading_level is not None and level > last_heading_level + 1:
                violations.append(
                    A11yViolation(
                        rule_id="heading-order",
                        severity="moderate",
                        node_id=node.node_id,
                        wcag_criterion="1.3.1 Info and Relationships",
                        message=f"Heading <{tag}> skips level after <h{last_heading_level}>.",
                        suggestion=f"Use <h{last_heading_level + 1}> to preserve heading hierarchy.",
                    )
                )
            last_heading_level = level

        if node.tab_index is not None:
            checks += 1
            if node.tab_index > 0:
                violations.append(
                    A11yViolation(
                        rule_id="no-positive-tabindex",
                        severity="moderate",
                        node_id=node.node_id,
                        wcag_criterion="2.4.3 Focus Order",
                        message=f"Avoid positive tabIndex ({node.tab_index}); use 0 or -1.",
                        suggestion="Replace positive tab_index with 0 and rely on DOM order.",
                    )
                )

        if node.foreground and node.background:
            checks += 1
            res = evaluate_contrast(
                ContrastRequest(
                    foreground=node.foreground,
                    background=node.background,
                    large_text=node.large_text,
                )
            )
            if not res.passes_aa:
                suggestion = suggest_accessible_color(
                    ContrastSuggestRequest(
                        foreground=node.foreground,
                        background=node.background,
                        target_level="AA",
                        large_text=node.large_text,
                    )
                )
                violations.append(
                    A11yViolation(
                        rule_id="color-contrast",
                        severity="serious",
                        node_id=node.node_id,
                        wcag_criterion="1.4.3 Contrast (Minimum)",
                        message=f"Contrast {res.contrast_ratio}:1 fails WCAG AA.",
                        suggestion=f"Use foreground {suggestion.suggested_foreground} ({suggestion.suggested_ratio}:1).",
                    )
                )

    total = max(checks, 1)
    score = round(max(0.0, (total - len(violations)) / total * 100.0), 1)
    return A11yAuditReport(
        passed=len(violations) == 0,
        score=score,
        total_checks=checks,
        violations=violations,
    )


class _DomExtractor(HTMLParser):
    """Lightweight HTML parser converting markup elements into DomNodeCheck items."""

    def __init__(self) -> None:
        super().__init__()
        self.nodes: List[DomNodeCheck] = []
        self._stack: List[Tuple[int, List[str]]] = []
        self._counter = 0

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        attr_map = {k.lower(): v for k, v in attrs}
        self._counter += 1
        node_id = attr_map.get("id") or f"{tag.lower()}-{self._counter}"

        tab_raw = attr_map.get("tabindex")
        tab_index: Optional[int] = None
        if tab_raw is not None:
            try:
                tab_index = int(tab_raw)
            except ValueError:
                tab_index = None

        style = attr_map.get("style") or ""
        fg = _extract_hex_style(style, "color")
        bg = _extract_hex_style(style, "background-color")

        node = DomNodeCheck(
            node_id=node_id,
            tag=tag.lower(),
            role=attr_map.get("role"),
            aria_label=attr_map.get("aria-label"),
            alt=attr_map.get("alt"),
            aria_hidden=(attr_map.get("aria-hidden") or "").lower() == "true",
            tab_index=tab_index,
            foreground=fg,
            background=bg,
        )
        idx = len(self.nodes)
        self.nodes.append(node)
        self._stack.append((idx, []))

    def handle_data(self, data: str) -> None:
        if self._stack:
            self._stack[-1][1].append(data)

    def handle_endtag(self, tag: str) -> None:
        if not self._stack:
            return
        idx, chunks = self._stack.pop()
        text = " ".join("".join(chunks).split())
        if text:
            self.nodes[idx].text = text


def _extract_hex_style(style: str, prop: str) -> Optional[str]:
    pattern = re.compile(rf"(?:^|;)\s*{re.escape(prop)}\s*:\s*(#[0-9a-fA-F]{{3,6}})\b", re.IGNORECASE)
    match = pattern.search(style)
    return match.group(1) if match else None


def audit_html(html: str) -> A11yAuditReport:
    """Parse an HTML snippet and run WCAG 2.1 DOM accessibility checks on its elements."""
    parser = _DomExtractor()
    parser.feed(html)
    parser.close()
    return audit_dom_nodes(parser.nodes)


def get_health() -> A11yHealthStatus:
    """Return service health metadata for a11y-audit."""
    return A11yHealthStatus()
