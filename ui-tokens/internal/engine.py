"""Core design token resolution and CSS export engine for ui-tokens."""

import re
from typing import Dict, Set
from .models import (
    CssExportResponse,
    DesignToken,
    ResolvedToken,
    ResolveTokensResponse,
    TokenSet,
    TokensHealthStatus,
)

_ALIAS_RE = re.compile(r"\{([a-zA-Z0-9_.-]+)\}")


def _resolve_value(
    name: str,
    tokens: Dict[str, DesignToken],
    visiting: Set[str],
    cache: Dict[str, str],
) -> str:
    if name in cache:
        return cache[name]
    if name in visiting:
        raise ValueError(f"Circular token alias detected involving '{name}'")
    token = tokens.get(name)
    if token is None:
        raise KeyError(f"Referenced token '{name}' does not exist")

    visiting.add(name)

    def _replace(match: re.Match[str]) -> str:
        ref = match.group(1)
        return _resolve_value(ref, tokens, visiting, cache)

    resolved = _ALIAS_RE.sub(_replace, token.value)
    visiting.remove(name)
    cache[name] = resolved
    return resolved


def resolve_token_set(token_set: TokenSet) -> ResolveTokensResponse:
    """Resolve all alias references (e.g. `{color.primary}`) in a TokenSet."""
    cache: Dict[str, str] = {}
    resolved_map: Dict[str, ResolvedToken] = {}
    for name, token in token_set.tokens.items():
        val = _resolve_value(name, token_set.tokens, set(), cache)
        resolved_map[name] = ResolvedToken(
            name=name,
            raw_value=token.value,
            resolved_value=val,
            token_type=token.token_type,
        )
    return ResolveTokensResponse(
        theme=token_set.theme,
        resolved=resolved_map,
        token_count=len(resolved_map),
    )


def merge_token_sets(base: TokenSet, override: TokenSet) -> TokenSet:
    """Merge a base TokenSet with a theme override TokenSet."""
    merged = dict(base.tokens)
    merged.update(override.tokens)
    return TokenSet(name=override.name or base.name, theme=override.theme, tokens=merged)


def to_css_var_name(token_name: str) -> str:
    """Convert dot/slash-delimited token name into a CSS custom property name."""
    sanitized = re.sub(r"[^a-zA-Z0-9_-]+", "-", token_name.strip()).strip("-").lower()
    return f"--{sanitized}"


def export_css_variables(token_set: TokenSet, selector: str = ":root") -> CssExportResponse:
    """Resolve aliases and export a TokenSet as CSS custom properties."""
    resolved_resp = resolve_token_set(token_set)
    lines = [f"{selector} {{"]
    for name in sorted(resolved_resp.resolved):
        item = resolved_resp.resolved[name]
        lines.append(f"  {to_css_var_name(name)}: {item.resolved_value};")
    lines.append("}")
    return CssExportResponse(
        theme=token_set.theme,
        css="\n".join(lines),
        token_count=resolved_resp.token_count,
    )


def get_health() -> TokensHealthStatus:
    """Return service health metadata for ui-tokens."""
    return TokensHealthStatus()
