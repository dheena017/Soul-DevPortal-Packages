"""Isolated internal unit tests for dataset-studio."""

import sys
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import compute_dataset_stats, curate_and_split_dataset
from internal.models import DatasetRecord, DatasetSplitConfig


def test_stats_and_dedup_split() -> None:
    records = [
        DatasetRecord(id="1", text="Hello world", label="pos"),
        DatasetRecord(id="2", text="  hello   world ", label="pos"),  # duplicate
        DatasetRecord(id="3", text="   ", label="neg"),  # empty
        DatasetRecord(id="4", text="Bad experience", label="neg"),
        DatasetRecord(id="5", text="Great product", label="pos"),
        DatasetRecord(id="6", text="Neutral note", label="neu"),
        DatasetRecord(id="7", text="Another sample", label="pos"),
    ]
    stats = compute_dataset_stats(records)
    assert stats.total_records == 7
    assert stats.duplicate_count == 1
    assert stats.empty_count == 1

    split = curate_and_split_dataset(
        records, DatasetSplitConfig(train_ratio=0.6, val_ratio=0.2, test_ratio=0.2, seed=7)
    )
    assert len(split.train) + len(split.val) + len(split.test) == 5
    assert len(split.train) == 3


if __name__ == "__main__":
    test_stats_and_dedup_split()
    print("OK internal: dataset-studio")
