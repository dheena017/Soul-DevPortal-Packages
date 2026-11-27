"""Pydantic schemas for audit-logs."""

from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class AuditEventInput(BaseModel):
    actor: str
    action: str
    resource: str
    status: str = "success"
    metadata: Dict[str, Any] = Field(default_factory=dict)
    ip_address: Optional[str] = None


class AuditRecord(BaseModel):
    id: int
    timestamp: str
    actor: str
    action: str
    resource: str
    status: str
    metadata: Dict[str, Any]
    ip_address: Optional[str] = None
    prev_hash: str
    record_hash: str


class AuditQueryResult(BaseModel):
    total: int
    records: List[AuditRecord] = Field(default_factory=list)


class ChainVerifyResult(BaseModel):
    valid: bool
    checked_records: int
    broken_at_id: Optional[int] = None


class AuditHealthStatus(BaseModel):
    package: str = "audit-logs"
    domain: str = "12. Security, Auth & Billing"
    status: Literal["ok"] = "ok"
    storage: str = "sqlite-wal-hashchain"
