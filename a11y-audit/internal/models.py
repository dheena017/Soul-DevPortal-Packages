"""Pydantic schemas for a11y-audit."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field

WcagLevel = Literal["AAA", "AA", "FAIL"]
ViolationSeverity = Literal["critical", "serious", "moderate"]


class ContrastRequest(BaseModel):
    foreground: str
    background: str
    large_text: bool = False


class ContrastResult(BaseModel):
    foreground: str
    background: str
    foreground_luminance: float
    background_luminance: float
    contrast_ratio: float
    passes_aa: bool
    passes_aaa: bool
    level: WcagLevel


class ContrastSuggestRequest(BaseModel):
    foreground: str
    background: str
    target_level: Literal["AA", "AAA"] = "AA"
    large_text: bool = False


class ContrastSuggestResult(BaseModel):
    original_foreground: str
    suggested_foreground: str
    background: str
    original_ratio: float
    suggested_ratio: float
    target_level: Literal["AA", "AAA"]
    changed: bool


class ContrastMatrixRequest(BaseModel):
    colors: Dict[str, str]
    large_text: bool = False


class ContrastMatrixEntry(BaseModel):
    foreground_name: str
    background_name: str
    foreground: str
    background: str
    contrast_ratio: float
    passes_aa: bool
    passes_aaa: bool
    level: WcagLevel


class ContrastMatrixResult(BaseModel):
    total_pairs: int
    passing_aa_count: int
    passing_aaa_count: int
    entries: List[ContrastMatrixEntry] = Field(default_factory=list)


class DomNodeCheck(BaseModel):
    node_id: str
    tag: str
    role: Optional[str] = None
    aria_label: Optional[str] = None
    text: Optional[str] = None
    alt: Optional[str] = None
    aria_hidden: bool = False
    tab_index: Optional[int] = None
    foreground: Optional[str] = None
    background: Optional[str] = None
    large_text: bool = False


class HtmlAuditRequest(BaseModel):
    html: str


class A11yViolation(BaseModel):
    rule_id: str
    severity: ViolationSeverity
    node_id: str
    wcag_criterion: str
    message: str
    suggestion: Optional[str] = None


class A11yAuditReport(BaseModel):
    passed: bool
    score: float
    total_checks: int
    violations: List[A11yViolation] = Field(default_factory=list)


class A11yHealthStatus(BaseModel):
    package: str = "a11y-audit"
    domain: str = "10. Design Systems & UI"
    status: Literal["ok"] = "ok"
    wcag_standard: str = "WCAG 2.1"
