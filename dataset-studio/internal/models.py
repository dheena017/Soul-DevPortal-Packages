"""Pydantic schemas for dataset-studio."""

from typing import Any, Dict, List, Literal, Optional
from pydantic import BaseModel, Field


class DatasetRecord(BaseModel):
    id: str
    text: str
    label: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)


class DatasetSplitConfig(BaseModel):
    train_ratio: float = 0.8
    val_ratio: float = 0.1
    test_ratio: float = 0.1
    seed: int = 42
    deduplicate: bool = True
    drop_empty: bool = True


class SplitRequest(BaseModel):
    records: List[DatasetRecord]
    config: DatasetSplitConfig = Field(default_factory=DatasetSplitConfig)


class DatasetStats(BaseModel):
    total_records: int
    unique_records: int
    duplicate_count: int
    empty_count: int
    avg_char_length: float
    label_distribution: Dict[str, int] = Field(default_factory=dict)


class SplitResult(BaseModel):
    train: List[DatasetRecord]
    val: List[DatasetRecord]
    test: List[DatasetRecord]
    stats: DatasetStats


class DatasetHealthStatus(BaseModel):
    package: str = "dataset-studio"
    domain: str = "13. Evaluation, Telemetry & Data"
    status: Literal["ok"] = "ok"
