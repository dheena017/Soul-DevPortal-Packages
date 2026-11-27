"""Pydantic schemas for core."""

from typing import Dict, List
from pydantic import BaseModel


class CapabilityReport(BaseModel):
    package: str = "core"
    domain: str = "0. Core Foundation"
    available_engines: Dict[str, bool]
    local_models: List[str] = []
    cloud_apis: List[str] = []
