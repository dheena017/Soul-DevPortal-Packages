"""Isolated internal unit tests for render-queue."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import RenderQueueStore
from internal.models import RenderJobCreate


def test_priority_and_retry_state_machine() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        store = RenderQueueStore(Path(tmp) / "queue.db")
        low = store.enqueue(RenderJobCreate(project_id="p1", priority=2, max_retries=1))
        high = store.enqueue(RenderJobCreate(project_id="p2", priority=9, max_retries=1))

        claimed1 = store.claim_next()
        assert claimed1 is not None and claimed1.job_id == high.job_id
        assert claimed1.attempts == 1

        # First failure -> re-queued because attempts(1) <= max_retries(1)
        retried = store.fail_job(high.job_id, "Transient GPU timeout")
        assert retried.status == "queued"

        claimed2 = store.claim_next()
        assert claimed2 is not None and claimed2.job_id == high.job_id
        assert claimed2.attempts == 2

        done = store.complete_job(high.job_id, output_uri="s3://renders/p2.mp4")
        assert done.status == "completed"
        assert done.output_uri == "s3://renders/p2.mp4"

        claimed3 = store.claim_next()
        assert claimed3 is not None and claimed3.job_id == low.job_id
        store.close()


if __name__ == "__main__":
    test_priority_and_retry_state_machine()
    print("OK internal: render-queue")
