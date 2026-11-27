"""Core standalone dataset profiling, deduplication, and splitting engine for dataset-studio."""

import hashlib
import random
from collections import Counter
from typing import List, Set
from .models import (
    DatasetHealthStatus,
    DatasetRecord,
    DatasetSplitConfig,
    DatasetStats,
    SplitResult,
)


def _norm_text_hash(text: str) -> str:
    normalized = " ".join(text.strip().lower().split())
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def compute_dataset_stats(records: List[DatasetRecord]) -> DatasetStats:
    """Compute uniqueness, empty count, average length, and label distribution."""
    seen: Set[str] = set()
    dup_count = 0
    empty_count = 0
    total_chars = 0
    labels: Counter[str] = Counter()

    for rec in records:
        stripped = rec.text.strip()
        if not stripped:
            empty_count += 1
        total_chars += len(rec.text)
        h = _norm_text_hash(rec.text)
        if h in seen:
            dup_count += 1
        else:
            seen.add(h)
        if rec.label is not None:
            labels[rec.label] += 1

    avg_len = round(total_chars / len(records), 2) if records else 0.0
    return DatasetStats(
        total_records=len(records),
        unique_records=len(seen),
        duplicate_count=dup_count,
        empty_count=empty_count,
        avg_char_length=avg_len,
        label_distribution=dict(sorted(labels.items())),
    )


def curate_and_split_dataset(
    records: List[DatasetRecord], config: DatasetSplitConfig | None = None
) -> SplitResult:
    """Clean, optionally deduplicate, deterministically shuffle, and split into train/val/test."""
    cfg = config or DatasetSplitConfig()
    ratio_sum = cfg.train_ratio + cfg.val_ratio + cfg.test_ratio
    if abs(ratio_sum - 1.0) > 1e-4:
        raise ValueError(f"Split ratios must sum to 1.0 (got {ratio_sum:.4f})")

    stats = compute_dataset_stats(records)
    cleaned: List[DatasetRecord] = []
    seen: Set[str] = set()

    for rec in records:
        if cfg.drop_empty and not rec.text.strip():
            continue
        if cfg.deduplicate:
            h = _norm_text_hash(rec.text)
            if h in seen:
                continue
            seen.add(h)
        cleaned.append(rec)

    rng = random.Random(cfg.seed)
    rng.shuffle(cleaned)

    n = len(cleaned)
    n_train = int(n * cfg.train_ratio)
    n_val = int(n * cfg.val_ratio)
    train = cleaned[:n_train]
    val = cleaned[n_train : n_train + n_val]
    test = cleaned[n_train + n_val :]

    return SplitResult(train=train, val=val, test=test, stats=stats)


def get_health() -> DatasetHealthStatus:
    """Return service health metadata for dataset-studio."""
    return DatasetHealthStatus()
