"""Pydantic schemas for ui-tokens."""

from typing import Dict, Literal
from pydantic import BaseModel, Field

TokenType = Literal["color", "spacing", "typography", "radius", "shadow"]
ThemeMode = Literal["light", "dark"]


class DesignToken(BaseModel):
    name: str
    value: str
    token_type: TokenType = "color"
    description: str = ""


class TokenSet(BaseModel):
    name: str = "default"
    theme: ThemeMode = "light"
    tokens: Dict[str, DesignToken] = Field(default_factory=dict)


class ResolvedToken(BaseModel):
    name: str
    raw_value: str
    resolved_value: str
    token_type: TokenType


class ResolveTokensResponse(BaseModel):
    theme: ThemeMode
    resolved: Dict[str, ResolvedToken]
    token_count: int


class CssExportResponse(BaseModel):
    theme: ThemeMode
    css: str
    token_count: int


class TokensHealthStatus(BaseModel):
    package: str = "ui-tokens"
    domain: str = "10. Design Systems & UI"
    status: Literal["ok"] = "ok"
    supported_types: list[TokenType] = Field(
        default_factory=lambda: ["color", "spacing", "typography", "radius", "shadow"]
    )
