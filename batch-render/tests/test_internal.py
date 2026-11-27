"""Isolated internal unit tests for batch-render."""

import sys
import tempfile
from pathlib import Path

PKG_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG_ROOT))

from internal.engine import (
    BatchRenderStore,
    list_render_presets,
    parse_csv_to_batch_request,
    plan_batch_render,
    register_render_preset,
)
from internal.models import (
    BatchRenderItem,
    BatchRenderJobRequest,
    CsvBatchRequest,
    RenderPreset,
    TaskStatusUpdateRequest,
)


def test_matrix_and_dedup() -> None:
    assert len(list_render_presets()) == 5
    req = BatchRenderJobRequest(
        job_name="spring-campaign",
        concurrency=2,
        composition_id="PromoCard",
        items=[
            BatchRenderItem(
                id="hero",
                source_path="in/hero.mp4",
                duration_sec=10.0,
                variables={"cta": "Buy Now"},
                presets=["1080p-landscape", "1080p-vertical"],
            ),
            # Duplicate of hero 1080p-landscape
            BatchRenderItem(
                id="hero-dup",
                source_path="in/hero.mp4",
                duration_sec=10.0,
                variables={"cta": "Buy Now"},
                presets=["1080p-landscape"],
            ),
        ],
    )
    plan = plan_batch_render(req)
    assert plan.total_tasks == 2
    assert plan.deduped_count == 1
    assert plan.estimated_wall_clock_sec > 0
    assert "remotion" in plan.tasks[0].remotion_args


def test_csv_parser_and_sqlite_queue() -> None:
    csv_text = (
        "id,source_path,duration_sec,presets,headline,cta\n"
        "ad1,in/a.mp4,15,1080p-landscape;720p-web,Spring Sale,Shop\n"
        "ad2,in/b.mp4,12,square-1080,New Drop,Learn More\n"
    )
    req = parse_csv_to_batch_request(
        CsvBatchRequest(job_name="csv-run", csv_text=csv_text, composition_id="AdTemplate")
    )
    assert len(req.items) == 2
    assert req.items[0].presets == ["1080p-landscape", "720p-web"]
    assert req.items[0].variables == {"headline": "Spring Sale", "cta": "Shop"}

    with tempfile.TemporaryDirectory() as tmp:
        store = BatchRenderStore(Path(tmp) / "batch.db")
        job = store.enqueue_job(req)
        assert job.total_tasks == 3
        assert job.status == "pending"

        # Complete 1st task, fail 2nd task
        t1 = job.tasks[0].task_id
        t2 = job.tasks[1].task_id
        store.update_task_status(job.job_id, t1, TaskStatusUpdateRequest(status="completed"))
        updated = store.update_task_status(
            job.job_id, t2, TaskStatusUpdateRequest(status="failed", error_message="oom")
        )
        assert updated.completed_tasks == 1
        assert updated.failed_tasks == 1
        assert updated.progress_pct == 33.33

        # Retry failed -> resets t2 to pending; cancel remaining pending
        retried = store.retry_failed_tasks(job.job_id)
        assert retried.failed_tasks == 0
        cancelled = store.cancel_job(job.job_id)
        assert cancelled.tasks[1].status == "cancelled"

    custom = register_render_preset(
        RenderPreset(name="story-hd", width=720, height=1280, fps=30, bitrate_kbps=3500)
    )
    assert custom.name == "story-hd"


if __name__ == "__main__":
    test_matrix_and_dedup()
    test_csv_parser_and_sqlite_queue()
    print("OK internal: batch-render")
